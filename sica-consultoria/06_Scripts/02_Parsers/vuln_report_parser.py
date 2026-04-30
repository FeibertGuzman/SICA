#!/usr/bin/env python3
"""
SICA Vulnerability Report Parser
Fase C: Cyber-Resilience - Parser de Reportes de Escaneo

Convierte reportes de diferentes herramientas (Nessus, OpenVAS, etc.)
en formato normalizado para analisis y dashboard.

Soporta: Nessus (.nessus), OpenVAS (.xml), JSON generico

Author: SICA Consulting
Version: 1.0.0
"""

import json
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import List, Dict, Optional, Union
from dataclasses import dataclass, asdict
from datetime import datetime
import argparse
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class VulnerabilityFinding:
    """Estandarizacion de hallazgo de vulnerabilidad"""
    tool: str
    tool_id: str
    title: str
    description: str
    severity: str  # CRITICAL, HIGH, MEDIUM, LOW, INFO
    cvss_score: Optional[float] = None
    cvss_vector: Optional[str] = None
    cve_ids: List[str] = None
    cwe_ids: List[str] = None
    host: str = ""
    port: Optional[int] = None
    protocol: str = ""
    service: str = ""
    solution: str = ""
    references: List[str] = None
    evidence: str = ""
    first_found: Optional[datetime] = None
    last_found: Optional[datetime] = None

    def to_dict(self) -> Dict:
        """Convierte a diccionario para serializacion"""
        result = asdict(self)
        # Convertir datetime a string
        if self.first_found:
            result['first_found'] = self.first_found.isoformat()
        if self.last_found:
            result['last_found'] = self.last_found.isoformat()
        return result


class NessusParser:
    """Parser para reportes Nessus (.nessus XML)"""

    SEVERITY_MAP = {
        '0': 'INFO',
        '1': 'LOW',
        '2': 'MEDIUM',
        '3': 'HIGH',
        '4': 'CRITICAL'
    }

    def parse(self, file_path: Path) -> List[VulnerabilityFinding]:
        """Parsea archivo .nessus"""
        logger.info(f"Parseando reporte Nessus: {file_path}")
        findings = []

        try:
            tree = ET.parse(file_path)
            root = tree.getroot()

            # Namespace de Nessus
            ns = {'ns': 'http://www.nessus.org/cm'}

            for report_host in root.findall('.//ReportHost'):
                host = report_host.get('name', '')

                for report_item in report_host.findall('.//ReportItem'):
                    finding = self._parse_report_item(report_item, host)
                    if finding:
                        findings.append(finding)

        except ET.ParseError as e:
            logger.error(f"Error parseando XML: {e}")
        except Exception as e:
            logger.error(f"Error inesperado: {e}")

        logger.info(f"Parseados {len(findings)} hallazgos de Nessus")
        return findings

    def _parse_report_item(self, item: ET.Element, host: str) -> Optional[VulnerabilityFinding]:
        """Parsea un ReportItem individual"""
        # Ignorar items informativos de Host Properties
        if item.get('pluginFamily') == 'Host Properties':
            return None

        plugin_id = item.get('pluginID', '')
        severity_num = item.get('severity', '0')
        severity = self.SEVERITY_MAP.get(severity_num, 'INFO')

        # Extraer campos
        title = self._get_text(item, 'plugin_name')
        description = self._get_text(item, 'description')
        solution = self._get_text(item, 'solution')
        cvss_score = self._get_float(item, 'cvss3_base_score') or self._get_float(item, 'cvss_base_score')
        cvss_vector = self._get_text(item, 'cvss3_vector') or self._get_text(item, 'cvss_vector')

        # Extraer CVEs
        cve_text = self._get_text(item, 'cve')
        cve_ids = [c.strip() for c in cve_text.split(',')] if cve_text else []

        # Extraer referencias
        refs = []
        see_also = self._get_text(item, 'see_also')
        if see_also:
            refs.extend([r.strip() for r in see_also.split('\n') if r.strip()])

        # Extraer evidence
        evidence = self._get_text(item, 'plugin_output', '')

        return VulnerabilityFinding(
            tool='Nessus',
            tool_id=plugin_id,
            title=title or 'Unknown',
            description=description or '',
            severity=severity,
            cvss_score=cvss_score,
            cvss_vector=cvss_vector,
            cve_ids=cve_ids,
            cwe_ids=[],  # Nessus no siempre incluye CWE
            host=host,
            port=int(item.get('port', 0)) if item.get('port') else None,
            protocol=item.get('protocol', ''),
            service=item.get('svc_name', ''),
            solution=solution or '',
            references=refs,
            evidence=evidence
        )

    def _get_text(self, element: ET.Element, tag: str, default: str = '') -> Optional[str]:
        """Extrae texto de un elemento hijo"""
        child = element.find(tag)
        return child.text if child is not None and child.text else default

    def _get_float(self, element: ET.Element, tag: str) -> Optional[float]:
        """Extrae valor float de un elemento hijo"""
        text = self._get_text(element, tag)
        try:
            return float(text) if text else None
        except ValueError:
            return None


class OpenVASParser:
    """Parser para reportes OpenVAS/Greenbone (.xml)"""

    def parse(self, file_path: Path) -> List[VulnerabilityFinding]:
        """Parsea archivo OpenVAS XML"""
        logger.info(f"Parseando reporte OpenVAS: {file_path}")
        findings = []

        try:
            tree = ET.parse(file_path)
            root = tree.getroot()

            # Buscar resultados
            for result in root.findall('.//result'):
                finding = self._parse_result(result)
                if finding:
                    findings.append(finding)

        except ET.ParseError as e:
            logger.error(f"Error parseando XML: {e}")
        except Exception as e:
            logger.error(f"Error inesperado: {e}")

        logger.info(f"Parseados {len(findings)} hallazgos de OpenVAS")
        return findings

    def _parse_result(self, result: ET.Element) -> Optional[VulnerabilityFinding]:
        """Parsea un resultado individual"""
        # Extraer host
        host_elem = result.find('host')
        host = host_elem.text if host_elem is not None else ''

        # Extraer puerto
        port_elem = result.find('port')
        port_str = port_elem.text if port_elem is not None else ''
        port = self._parse_port(port_str)

        # Severidad
        severity_elem = result.find('severity')
        severity_val = float(severity_elem.text) if severity_elem is not None and severity_elem.text else 0.0
        severity = self._severity_from_score(severity_val)

        # NVT (vulnerability test)
        nvt = result.find('nvt')
        if nvt is None:
            return None

        nvt_id = nvt.get('oid', '')
        title = self._get_text(nvt, 'name')

        # CVSS
        cvss_base = self._get_text(nvt, 'cvss_base')
        cvss_score = float(cvss_base) if cvss_base else None

        # CVEs
        cve_text = self._get_text(nvt, 'cve')
        cve_ids = [c.strip() for c in cve_text.split(',') if c.strip() and c != 'NOCVE']

        # CWEs
        cwe_text = self._get_text(nvt, 'cwe')
        cwe_ids = [c.strip() for c in cwe_text.split(',') if c.strip() and c != 'NOCWE']

        # Descripcion y solucion
        description = self._get_text(result, 'description')
        solution = self._get_text(nvt, 'solution')

        # Referencias
        refs = []
        refs_elem = nvt.find('refs')
        if refs_elem is not None:
            for ref in refs_elem.findall('ref'):
                ref_type = ref.get('type', '')
                ref_id = ref.get('id', '')
                if ref_type and ref_id:
                    refs.append(f"{ref_type}:{ref_id}")

        # Evidence
        detection = result.find('detection')
        evidence = ET.tostring(detection, encoding='unicode') if detection is not None else ''

        return VulnerabilityFinding(
            tool='OpenVAS',
            tool_id=nvt_id,
            title=title or 'Unknown',
            description=description or '',
            severity=severity,
            cvss_score=cvss_score,
            cvss_vector='',
            cve_ids=cve_ids,
            cwe_ids=cwe_ids,
            host=host,
            port=port,
            protocol='',
            service='',
            solution=solution or '',
            references=refs,
            evidence=evidence
        )

    def _parse_port(self, port_str: str) -> Optional[int]:
        """Extrae numero de puerto de string"""
        if not port_str:
            return None
        try:
            # Formato tipico: "22/tcp" o "general/tcp"
            if '/' in port_str:
                port_part = port_str.split('/')[0]
                return int(port_part) if port_part.isdigit() else None
            return int(port_str)
        except ValueError:
            return None

    def _severity_from_score(self, score: float) -> str:
        """Convierte score CVSS a severidad"""
        if score >= 9.0:
            return 'CRITICAL'
        elif score >= 7.0:
            return 'HIGH'
        elif score >= 4.0:
            return 'MEDIUM'
        elif score > 0:
            return 'LOW'
        return 'INFO'

    def _get_text(self, element: ET.Element, tag: str, default: str = '') -> Optional[str]:
        """Extrae texto de un elemento hijo"""
        child = element.find(tag)
        return child.text if child is not None and child.text else default


class VulnerabilityNormalizer:
    """Normaliza y enriquece hallazgos de multiples fuentes"""

    def __init__(self):
        self.parsers = {
            'nessus': NessusParser(),
            'openvas': OpenVASParser(),
        }

    def parse_file(self, file_path: Union[str, Path]) -> List[VulnerabilityFinding]:
        """
        Detecta tipo de archivo y parsea apropiadamente

        Args:
            file_path: Ruta al archivo de reporte

        Returns:
            Lista de VulnerabilityFinding normalizados
        """
        file_path = Path(file_path)

        if not file_path.exists():
            raise FileNotFoundError(f"Archivo no encontrado: {file_path}")

        # Detectar tipo por extension y contenido
        content = file_path.read_text(errors='ignore')

        if 'Nessus' in content or file_path.suffix == '.nessus':
            return self.parsers['nessus'].parse(file_path)
        elif 'OpenVAS' in content or 'Greenbone' in content:
            return self.parsers['openvas'].parse(file_path)
        else:
            raise ValueError(f"Formato de archivo no soportado: {file_path}")

    def normalize(self, findings: List[VulnerabilityFinding]) -> List[VulnerabilityFinding]:
        """
        Aplica normalizaciones y enriquecimientos adicionales
        """
        normalized = []

        for finding in findings:
            # Normalizar severidad
            finding.severity = self._normalize_severity(finding.severity)

            # Enriquecer con metadata si es necesario
            # (aqui se podria agregar consulta a CVE database, etc.)

            normalized.append(finding)

        return normalized

    def _normalize_severity(self, severity: str) -> str:
        """Normaliza texto de severidad"""
        severity_map = {
            'critical': 'CRITICAL',
            'high': 'HIGH',
            'medium': 'MEDIUM',
            'low': 'LOW',
            'info': 'INFO',
            'informational': 'INFO',
            'none': 'INFO',
        }
        return severity_map.get(severity.lower(), severity.upper())


class ReportExporter:
    """Exporta hallazgos a diferentes formatos"""

    def to_json(self, findings: List[VulnerabilityFinding], output_path: Path):
        """Exporta a JSON"""
        data = [f.to_dict() for f in findings]
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        logger.info(f"Exportados {len(findings)} hallazgos a JSON: {output_path}")

    def to_csv(self, findings: List[VulnerabilityFinding], output_path: Path):
        """Exporta a CSV"""
        import csv

        if not findings:
            logger.warning("No hay hallazgos para exportar")
            return

        # Campos a exportar
        fieldnames = [
            'tool', 'tool_id', 'title', 'severity', 'cvss_score',
            'host', 'port', 'protocol', 'service', 'cve_ids',
            'cwe_ids', 'description', 'solution'
        ]

        with open(output_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for finding in findings:
                row = finding.to_dict()
                # Convertir listas a strings para CSV
                row['cve_ids'] = '|'.join(row.get('cve_ids', []))
                row['cwe_ids'] = '|'.join(row.get('cwe_ids', []))
                # Limitar campos largos
                row['description'] = (row.get('description', '')[:500] + '...') if len(row.get('description', '')) > 500 else row.get('description', '')
                writer.writerow({k: row.get(k, '') for k in fieldnames})

        logger.info(f"Exportados {len(findings)} hallazgos a CSV: {output_path}")

    def generate_summary(self, findings: List[VulnerabilityFinding]) -> Dict:
        """Genera resumen estadistico"""
        total = len(findings)

        by_severity = {}
        by_tool = {}
        by_host = {}
        by_cve = set()

        for finding in findings:
            # Por severidad
            by_severity[finding.severity] = by_severity.get(finding.severity, 0) + 1

            # Por herramienta
            by_tool[finding.tool] = by_tool.get(finding.tool, 0) + 1

            # Por host
            by_host[finding.host] = by_host.get(finding.host, 0) + 1

            # CVEs unicos
            if finding.cve_ids:
                by_cve.update(finding.cve_ids)

        return {
            'total_findings': total,
            'by_severity': by_severity,
            'by_tool': by_tool,
            'unique_hosts': len(by_host),
            'unique_cves': len(by_cve),
            'top_hosts': sorted(by_host.items(), key=lambda x: x[1], reverse=True)[:10]
        }


def main():
    """Funcion principal"""
    parser = argparse.ArgumentParser(
        description='SICA Vulnerability Report Parser - Normaliza reportes de escaneo'
    )
    parser.add_argument(
        'input',
        type=str,
        help='Archivo de reporte a parsear (Nessus .nessus, OpenVAS .xml)'
    )
    parser.add_argument(
        '--output',
        '-o',
        type=str,
        default='parsed_findings.json',
        help='Archivo de salida (default: parsed_findings.json)'
    )
    parser.add_argument(
        '--format',
        '-f',
        choices=['json', 'csv', 'both'],
        default='json',
        help='Formato de salida'
    )

    args = parser.parse_args()

    # Inicializar componentes
    normalizer = VulnerabilityNormalizer()
    exporter = ReportExporter()

    # Parsear archivo
    logger.info(f"Procesando: {args.input}")
    findings = normalizer.parse_file(args.input)

    if not findings:
        logger.warning("No se encontraron hallazgos en el archivo")
        return

    # Normalizar
    findings = normalizer.normalize(findings)

    # Generar resumen
    summary = exporter.generate_summary(findings)
    logger.info("\n" + "=" * 60)
    logger.info("RESUMEN DE HALLAZGOS")
    logger.info("=" * 60)
    logger.info(f"Total: {summary['total_findings']}")
    logger.info(f"Por severidad: {summary['by_severity']}")
    logger.info(f"Herramientas: {summary['by_tool']}")
    logger.info(f"Hosts unicos: {summary['unique_hosts']}")
    logger.info(f"CVEs unicos: {summary['unique_cves']}")
    logger.info("=" * 60)

    # Exportar
    output_path = Path(args.output)

    if args.format in ['json', 'both']:
        json_path = output_path.with_suffix('.json')
        exporter.to_json(findings, json_path)

    if args.format in ['csv', 'both']:
        csv_path = output_path.with_suffix('.csv')
        exporter.to_csv(findings, csv_path)


if __name__ == '__main__':
    main()
