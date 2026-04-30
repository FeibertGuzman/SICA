#!/usr/bin/env python3
"""
SICA CVE/NVD Intelligence Fetcher
Fase I: Intelligence - Automatizacion de Recoleccion de Inteligencia

Este script automatiza la descarga y procesamiento de datos CVE desde
la API del National Vulnerability Database (NVD) de NIST.

Author: SICA Consulting
Version: 1.0.0
License: MIT
"""

import json
import time
import logging
import argparse
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Optional
import requests
from dataclasses import dataclass

# Configuracion de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('sica_cve_fetcher.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Constantes
NVD_API_BASE = "https://services.nvd.nist.gov/rest/json/cves/2.0"
RATE_LIMIT_DELAY = 6  # Segundos entre requests (NVD limit: 10s sin API key)
RESULTS_PER_PAGE = 2000


@dataclass
class CVSSMetrics:
    """Representa metricas CVSS de una vulnerabilidad"""
    version: str
    base_score: float
    severity: str
    vector_string: str
    exploitability_score: Optional[float] = None
    impact_score: Optional[float] = None


@dataclass
class Vulnerability:
    """Representa una vulnerabilidad procesada"""
    cve_id: str
    published_date: datetime
    last_modified: datetime
    description: str
    cvss_v31: Optional[CVSSMetrics] = None
    cvss_v30: Optional[CVSSMetrics] = None
    cwes: List[str] = None
    references: List[str] = None
    affected_products: List[str] = None


class NVDClient:
    """Cliente para interactuar con la API de NVD"""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key
        self.session = requests.Session()
        self.session.headers.update({
            'Accept': 'application/json',
            'User-Agent': 'SICA-CVE-Fetcher/1.0'
        })
        if api_key:
            self.session.headers.update({'apiKey': api_key})
            self.rate_limit_delay = 0.6  # Con API key: mas rapido
        else:
            self.rate_limit_delay = 6.0  # Sin API key: 10 req/min

    def fetch_cves(self, start_date: datetime, end_date: datetime) -> List[Dict]:
        """
        Descarga CVEs desde NVD para un rango de fechas

        Args:
            start_date: Fecha inicial
            end_date: Fecha final

        Returns:
            Lista de CVEs en formato dict
        """
        cves = []
        start_index = 0

        logger.info(f"Descargando CVEs desde {start_date} hasta {end_date}")

        while True:
            params = {
                'pubStartDate': start_date.strftime('%Y-%m-%dT%H:%M:%S.000'),
                'pubEndDate': end_date.strftime('%Y-%m-%dT%H:%M:%S.000'),
                'resultsPerPage': RESULTS_PER_PAGE,
                'startIndex': start_index
            }

            try:
                logger.debug(f"Request params: {params}")
                response = self.session.get(NVD_API_BASE, params=params)
                response.raise_for_status()

                data = response.json()
                vulnerabilities = data.get('vulnerabilities', [])

                if not vulnerabilities:
                    break

                cves.extend(vulnerabilities)
                logger.info(f"Descargados {len(vulnerabilities)} CVEs (total: {len(cves)})")

                # Verificar si hay mas resultados
                total_results = data.get('totalResults', 0)
                if start_index + len(vulnerabilities) >= total_results:
                    break

                start_index += RESULTS_PER_PAGE

                # Rate limiting
                time.sleep(self.rate_limit_delay)

            except requests.exceptions.RequestException as e:
                logger.error(f"Error en request: {e}")
                time.sleep(60)  # Esperar antes de reintentar
                continue
            except json.JSONDecodeError as e:
                logger.error(f"Error decodificando JSON: {e}")
                break

        logger.info(f"Descarga completada. Total CVEs: {len(cves)}")
        return cves


class CVEProcessor:
    """Procesa y enriquece datos de CVE"""

    @staticmethod
    def parse_cvss(metrics: Dict) -> Optional[CVSSMetrics]:
        """Extrae metricas CVSS de los datos NVD"""
        if not metrics:
            return None

        cvss_data = metrics.get('cvssData', {})
        return CVSSMetrics(
            version=cvss_data.get('version', ''),
            base_score=cvss_data.get('baseScore', 0.0),
            severity=cvss_data.get('baseSeverity', 'UNKNOWN'),
            vector_string=cvss_data.get('vectorString', ''),
            exploitability_score=metrics.get('exploitabilityScore'),
            impact_score=metrics.get('impactScore')
        )

    @staticmethod
    def process_cve(cve_data: Dict) -> Vulnerability:
        """Procesa un CVE individual"""
        cve = cve_data.get('cve', {})

        # Extraer ID y fechas
        cve_id = cve.get('id', '')
        published = datetime.fromisoformat(cve.get('published', '').replace('Z', '+00:00'))
        modified = datetime.fromisoformat(cve.get('lastModified', '').replace('Z', '+00:00'))

        # Extraer descripcion (preferir ingles)
        descriptions = cve.get('descriptions', [])
        description = ''
        for desc in descriptions:
            if desc.get('lang') == 'en':
                description = desc.get('value', '')
                break
        if not description and descriptions:
            description = descriptions[0].get('value', '')

        # Extraer metricas CVSS
        metrics = cve.get('metrics', {})
        cvss_v31 = None
        cvss_v30 = None

        if 'cvssMetricV31' in metrics:
            cvss_v31 = CVEProcessor.parse_cvss(metrics['cvssMetricV31'][0])
        elif 'cvssMetricV30' in metrics:
            cvss_v30 = CVEProcessor.parse_cvss(metrics['cvssMetricV30'][0])

        # Extraer CWEs
        cwes = []
        weaknesses = cve.get('weaknesses', [])
        for weakness in weaknesses:
            for desc in weakness.get('description', []):
                if desc.get('lang') == 'en':
                    cwes.append(desc.get('value', ''))

        # Extraer referencias
        references = [
            ref.get('url', '')
            for ref in cve.get('references', [])
        ]

        return Vulnerability(
            cve_id=cve_id,
            published_date=published,
            last_modified=modified,
            description=description,
            cvss_v31=cvss_v31,
            cvss_v30=cvss_v30,
            cwes=cwes,
            references=references,
            affected_products=[]
        )


class CVEDatabase:
    """Gestiona el almacenamiento de CVEs"""

    def __init__(self, output_dir: str = "./cve_data"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def save_cves(self, cves: List[Vulnerability], filename: str = None):
        """Guarda CVEs a archivo JSON"""
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"cves_{timestamp}.json"

        filepath = self.output_dir / filename

        data = []
        for cve in cves:
            cve_dict = {
                'cve_id': cve.cve_id,
                'published_date': cve.published_date.isoformat(),
                'last_modified': cve.last_modified.isoformat(),
                'description': cve.description,
                'cvss_v31': {
                    'version': cve.cvss_v31.version,
                    'base_score': cve.cvss_v31.base_score,
                    'severity': cve.cvss_v31.severity,
                    'vector_string': cve.cvss_v31.vector_string
                } if cve.cvss_v31 else None,
                'cvss_v30': {
                    'version': cve.cvss_v30.version,
                    'base_score': cve.cvss_v30.base_score,
                    'severity': cve.cvss_v30.severity,
                    'vector_string': cve.cvss_v30.vector_string
                } if cve.cvss_v30 else None,
                'cwes': cve.cwes,
                'references': cve.references
            }
            data.append(cve_dict)

        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        logger.info(f"Guardados {len(cves)} CVEs en {filepath}")

    def generate_summary(self, cves: List[Vulnerability]) -> Dict:
        """Genera resumen estadistico de CVEs"""
        total = len(cves)
        critical = sum(1 for c in cves if c.cvss_v31 and c.cvss_v31.severity == 'CRITICAL')
        high = sum(1 for c in cves if c.cvss_v31 and c.cvss_v31.severity == 'HIGH')
        medium = sum(1 for c in cves if c.cvss_v31 and c.cvss_v31.severity == 'MEDIUM')
        low = sum(1 for c in cves if c.cvss_v31 and c.cvss_v31.severity == 'LOW')

        summary = {
            'total_cves': total,
            'by_severity': {
                'critical': critical,
                'high': high,
                'medium': medium,
                'low': low,
                'unknown': total - critical - high - medium - low
            },
            'date_range': {
                'oldest': min(c.published_date for c in cves).isoformat() if cves else None,
                'newest': max(c.published_date for c in cves).isoformat() if cves else None
            }
        }

        return summary


def main():
    """Funcion principal"""
    parser = argparse.ArgumentParser(
        description='SICA CVE Fetcher - Descarga inteligencia de vulnerabilidades NVD'
    )
    parser.add_argument(
        '--days',
        type=int,
        default=7,
        help='Dias hacia atras para descargar (default: 7)'
    )
    parser.add_argument(
        '--api-key',
        type=str,
        help='API Key de NVD (opcional, para rate limit mas alto)'
    )
    parser.add_argument(
        '--output',
        type=str,
        default='./cve_data',
        help='Directorio de salida (default: ./cve_data)'
    )
    parser.add_argument(
        '--severity',
        choices=['CRITICAL', 'HIGH', 'MEDIUM', 'LOW', 'ALL'],
        default='ALL',
        help='Filtrar por severidad'
    )

    args = parser.parse_args()

    # Calcular fechas
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=args.days)

    logger.info("=" * 60)
    logger.info("SICA CVE Intelligence Fetcher")
    logger.info(f"Periodo: {start_date} hasta {end_date}")
    logger.info("=" * 60)

    # Inicializar componentes
    client = NVDClient(api_key=args.api_key)
    processor = CVEProcessor()
    database = CVEDatabase(output_dir=args.output)

    # Descargar CVEs
    raw_cves = client.fetch_cves(start_date, end_date)

    if not raw_cves:
        logger.warning("No se encontraron CVEs en el periodo especificado")
        return

    # Procesar CVEs
    logger.info("Procesando CVEs...")
    vulnerabilities = [
        processor.process_cve(cve_data)
        for cve_data in raw_cves
    ]

    # Filtrar por severidad si se especifico
    if args.severity != 'ALL':
        vulnerabilities = [
            v for v in vulnerabilities
            if (v.cvss_v31 and v.cvss_v31.severity == args.severity) or
               (v.cvss_v30 and v.cvss_v30.severity == args.severity)
        ]
        logger.info(f"Filtrados a {len(vulnerabilities)} CVEs de severidad {args.severity}")

    # Guardar datos
    database.save_cves(vulnerabilities)

    # Generar y mostrar resumen
    summary = database.generate_summary(vulnerabilities)
    logger.info("\n" + "=" * 60)
    logger.info("RESUMEN DE DESCARGA")
    logger.info("=" * 60)
    logger.info(f"Total CVEs: {summary['total_cves']}")
    logger.info(f"  CRITICAL: {summary['by_severity']['critical']}")
    logger.info(f"  HIGH: {summary['by_severity']['high']}")
    logger.info(f"  MEDIUM: {summary['by_severity']['medium']}")
    logger.info(f"  LOW: {summary['by_severity']['low']}")
    logger.info(f"  UNKNOWN: {summary['by_severity']['unknown']}")
    logger.info(f"Rango de fechas: {summary['date_range']['oldest']} a {summary['date_range']['newest']}")
    logger.info("=" * 60)


if __name__ == '__main__':
    main()
