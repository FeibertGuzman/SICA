#!/usr/bin/env python3
"""
SICA Risk Heatmap Generator
Fase A: Accessibility - Generacion de Mapas de Calor de Riesgo

Genera visualizaciones interactivas de matrices de riesgo
en formatos HTML y exportables a PDF.

Author: SICA Consulting
Version: 1.0.0
"""

import json
import argparse
from pathlib import Path
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class RiskItem:
    """Representa un item de riesgo"""
    id: str
    name: str
    probability: int  # 1-5
    impact: int       # 1-5
    category: str
    owner: str
    value: float = 0.0  # Valor del activo

    @property
    def risk_score(self) -> int:
        """Calcula score de riesgo (1-25)"""
        return self.probability * self.impact

    @property
    def zone(self) -> str:
        """Determina zona del riesgo"""
        score = self.risk_score
        if score >= 15:  # 5x3, 3x5, 4x4, 5x4, 4x5, 5x5
            return 'RED'
        elif score >= 8:  # 2x4, 4x2, 3x3, 2x5, 5x2, etc.
            return 'YELLOW'
        else:
            return 'GREEN'


class RiskHeatmapGenerator:
    """Genera heatmaps de riesgo en HTML"""

    def __init__(self):
        self.probability_labels = [
            'Muy Baja',
            'Baja',
            'Media',
            'Alta',
            'Muy Alta'
        ]
        self.impact_labels = [
            'Insignificante',
            'Menor',
            'Moderado',
            'Mayor',
            'Catastrofico'
        ]

    def generate_html(self, risks: List[RiskItem], title: str = "Risk Heatmap") -> str:
        """Genera HTML del heatmap"""

        # Crear matriz 5x5
        matrix = self._create_matrix(risk)

        # Calcular estadisticas
        stats = self._calculate_stats(risks)

        # Generar HTML
        html = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - SICA Risk Heatmap</title>
    <style>
        * {{
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }}

        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            color: #e0e0e0;
            min-height: 100vh;
            padding: 20px;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
        }}

        header {{
            text-align: center;
            margin-bottom: 30px;
            padding: 20px;
            background: rgba(255, 255, 255, 0.05);
            border-radius: 10px;
            border-left: 4px solid #00d4aa;
        }}

        h1 {{
            color: #00d4aa;
            font-size: 2em;
            margin-bottom: 10px;
        }}

        .subtitle {{
            color: #888;
            font-size: 0.9em;
        }}

        .heatmap-container {{
            background: rgba(255, 255, 255, 0.03);
            border-radius: 15px;
            padding: 30px;
            margin-bottom: 30px;
        }}

        .heatmap-title {{
            text-align: center;
            margin-bottom: 20px;
            font-size: 1.3em;
            color: #fff;
        }}

        .heatmap-wrapper {{
            display: flex;
            justify-content: center;
            align-items: flex-start;
            gap: 20px;
        }}

        .y-axis-label {{
            writing-mode: vertical-rl;
            text-orientation: mixed;
            transform: rotate(180deg);
            color: #00d4aa;
            font-weight: bold;
            padding: 10px;
            text-align: center;
        }}

        .heatmap-grid {{
            display: grid;
            grid-template-columns: auto repeat(5, 1fr);
            gap: 2px;
            background: rgba(0, 0, 0, 0.3);
            padding: 2px;
            border-radius: 8px;
        }}

        .cell {{
            width: 100px;
            height: 80px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            border-radius: 4px;
            transition: all 0.3s ease;
            cursor: pointer;
            position: relative;
        }}

        .cell:hover {{
            transform: scale(1.05);
            z-index: 10;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.4);
        }}

        .cell-header {{
            background: rgba(255, 255, 255, 0.1);
            font-weight: bold;
            font-size: 0.8em;
            text-align: center;
        }}

        .cell-content {{
            font-size: 0.7em;
            text-align: center;
        }}

        .cell-count {{
            font-size: 1.2em;
            font-weight: bold;
        }}

        /* Colores de zona */
        .zone-red {{
            background: linear-gradient(135deg, #dc3545, #c82333);
            color: white;
        }}

        .zone-yellow {{
            background: linear-gradient(135deg, #ffc107, #e0a800);
            color: #000;
        }}

        .zone-green {{
            background: linear-gradient(135deg, #28a745, #1e7e34);
            color: white;
        }}

        .x-axis-label {{
            text-align: center;
            color: #00d4aa;
            font-weight: bold;
            padding: 10px;
            margin-top: 10px;
        }}

        .x-labels {{
            display: grid;
            grid-template-columns: auto repeat(5, 1fr);
            gap: 2px;
            margin-left: 40px;
            margin-top: 5px;
        }}

        .x-label {{
            text-align: center;
            font-size: 0.75em;
            color: #aaa;
        }}

        /* Leyenda */
        .legend {{
            display: flex;
            justify-content: center;
            gap: 30px;
            margin-top: 20px;
            flex-wrap: wrap;
        }}

        .legend-item {{
            display: flex;
            align-items: center;
            gap: 8px;
        }}

        .legend-color {{
            width: 20px;
            height: 20px;
            border-radius: 4px;
        }}

        .legend-text {{
            font-size: 0.9em;
        }}

        /* Estadisticas */
        .stats-container {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}

        .stat-card {{
            background: rgba(255, 255, 255, 0.05);
            border-radius: 10px;
            padding: 20px;
            text-align: center;
            border-left: 4px solid #00d4aa;
        }}

        .stat-value {{
            font-size: 2.5em;
            font-weight: bold;
            color: #00d4aa;
        }}

        .stat-label {{
            color: #888;
            font-size: 0.9em;
            margin-top: 5px;
        }}

        /* Lista de riesgos */
        .risks-container {{
            background: rgba(255, 255, 255, 0.03);
            border-radius: 15px;
            padding: 30px;
        }}

        .risks-title {{
            font-size: 1.3em;
            color: #fff;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 2px solid #00d4aa;
        }}

        .risk-list {{
            list-style: none;
        }}

        .risk-item {{
            background: rgba(255, 255, 255, 0.05);
            border-radius: 8px;
            padding: 15px;
            margin-bottom: 10px;
            border-left: 4px solid;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}

        .risk-item.red {{
            border-left-color: #dc3545;
        }}

        .risk-item.yellow {{
            border-left-color: #ffc107;
        }}

        .risk-item.green {{
            border-left-color: #28a745;
        }}

        .risk-info {{
            flex: 1;
        }}

        .risk-name {{
            font-weight: bold;
            color: #fff;
            margin-bottom: 5px;
        }}

        .risk-meta {{
            font-size: 0.85em;
            color: #888;
        }}

        .risk-score {{
            font-size: 1.5em;
            font-weight: bold;
            color: #00d4aa;
        }}

        /* Responsive */
        @media (max-width: 768px) {{
            .heatmap-wrapper {{
                flex-direction: column;
                align-items: center;
            }}

            .cell {{
                width: 60px;
                height: 60px;
            }}

            .y-axis-label {{
                writing-mode: horizontal-tb;
                transform: none;
            }}

            .stats-container {{
                grid-template-columns: repeat(2, 1fr);
            }}
        }}

        /* Footer */
        footer {{
            text-align: center;
            margin-top: 30px;
            padding: 20px;
            color: #666;
            font-size: 0.85em;
        }}

        .sica-brand {{
            color: #00d4aa;
            font-weight: bold;
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>{title}</h1>
            <p class="subtitle">Matriz de Riesgo S-I-CA | Generado: {datetime.now().strftime('%Y-%m-%d %H:%M')}</p>
        </header>

        <!-- Estadisticas -->
        <div class="stats-container">
            <div class="stat-card">
                <div class="stat-value">{stats['total']}</div>
                <div class="stat-label">Total Riesgos</div>
            </div>
            <div class="stat-card">
                <div class="stat-value" style="color: #dc3545;">{stats['red']}</div>
                <div class="stat-label">Zona Roja</div>
            </div>
            <div class="stat-card">
                <div class="stat-value" style="color: #ffc107;">{stats['yellow']}</div>
                <div class="stat-label">Zona Amarilla</div>
            </div>
            <div class="stat-card">
                <div class="stat-value" style="color: #28a745;">{stats['green']}</div>
                <div class="stat-label">Zona Verde</div>
            </div>
        </div>

        <!-- Heat Map -->
        <div class="heatmap-container">
            <div class="heatmap-title">Mapa de Calor de Riesgos</div>
            <div class="heatmap-wrapper">
                <div class="y-axis-label">
                    PROBABILIDAD
                </div>
                <div>
                    <div class="heatmap-grid">
                        <!-- Header row -->
                        <div class="cell cell-header"></div>
                        <div class="cell cell-header">Insignificante</div>
                        <div class="cell cell-header">Menor</div>
                        <div class="cell cell-header">Moderado</div>
                        <div class="cell cell-header">Mayor</div>
                        <div class="cell cell-header">Catastrofico</div>

                        <!-- Grid cells -->
                        {self._generate_grid_cells(matrix)}
                    </div>
                    <div class="x-labels">
                        <div></div>
                        <div class="x-label">Insignificante</div>
                        <div class="x-label">Menor</div>
                        <div class="x-label">Moderado</div>
                        <div class="x-label">Mayor</div>
                        <div class="x-label">Catastrofico</div>
                    </div>
                </div>
            </div>
            <div class="x-axis-label">IMPACTO</div>

            <!-- Leyenda -->
            <div class="legend">
                <div class="legend-item">
                    <div class="legend-color zone-red"></div>
                    <span class="legend-text">Rechace (R) - Accion inmediata</span>
                </div>
                <div class="legend-item">
                    <div class="legend-color zone-yellow"></div>
                    <span class="legend-text">Gestione (G) - Plan de accion</span>
                </div>
                <div class="legend-item">
                    <div class="legend-color zone-green"></div>
                    <span class="legend-text">Aceptable (A) - Monitoreo</span>
                </div>
            </div>
        </div>

        <!-- Lista de Riesgos -->
        <div class="risks-container">
            <div class="risks-title">Detalle de Riesgos Identificados</div>
            <ul class="risk-list">
                {self._generate_risk_list(risks)}
            </ul>
        </div>

        <footer>
            <p>Generado por <span class="sica-brand">SICA Consulting</span> - Security by Design, Intelligence, Cyber-Resilience, Accessibility</p>
            <p>Metodologia S-I-C-A Framework v1.0</p>
        </footer>
    </div>

    <script>
        // Agregar interaccion simple
        document.querySelectorAll('.risk-item').forEach(item => {{
            item.addEventListener('click', () => {{
                item.style.backgroundColor = 'rgba(255, 255, 255, 0.1)';
                setTimeout(() => {{
                    item.style.backgroundColor = '';
                }}, 200);
            }});
        }});
    </script>
</body>
</html>"""
        return html

    def _create_matrix(self, risks: List[RiskItem]) -> List[List[Dict]]:
        """Crea matriz 5x5 de riesgos"""
        matrix = [[{"risks": [], "count": 0} for _ in range(5)] for _ in range(5)]

        for risk in risks:
            # Matriz invertida: prob (5-1) en filas, impact (1-5) en columnas
            row = 5 - risk.probability  # 5->0, 4->1, etc.
            col = risk.impact - 1       # 1->0, 2->1, etc.

            if 0 <= row < 5 and 0 <= col < 5:
                matrix[row][col]["risks"].append(risk)
                matrix[row][col]["count"] += 1

        return matrix

    def _generate_grid_cells(self, matrix: List[List[Dict]]) -> str:
        """Genera celdas del grid HTML"""
        cells_html = ""
        prob_labels = ['Muy Alta', 'Alta', 'Media', 'Baja', 'Muy Baja']

        for i, row in enumerate(matrix):
            # Label de probabilidad
            cells_html += f'<div class="cell cell-header">{prob_labels[i]}</div>\n'

            for cell in row:
                # Determinar zona por posicion
                zone = self._get_zone_by_position(i, cell["risks"])
                count = cell["count"]

                cells_html += f'''
                    <div class="cell zone-{zone.lower()}">
                        <div class="cell-count">{count}</div>
                        <div class="cell-content">{'riesgo' if count == 1 else 'riesgos'}</div>
                    </div>
                '''

        return cells_html

    def _get_zone_by_position(self, row: int, risks: List[RiskItem]) -> str:
        """Determina zona por posicion en matriz"""
        if risks:
            return risks[0].zone.lower()

        # Logica por posicion si no hay riesgos
        # Row 0-1 (Muy Alta/Alta) + Col 3-4 = Rojo
        # Row 0-2 + Col 2-4 = Amarillo
        # Resto = Verde

        if row <= 1:  # Muy Alta, Alta
            return 'red'
        elif row <= 2:  # Media
            return 'yellow'
        return 'green'

    def _calculate_stats(self, risks: List[RiskItem]) -> Dict:
        """Calcula estadisticas de riesgos"""
        return {
            'total': len(risks),
            'red': sum(1 for r in risks if r.zone == 'RED'),
            'yellow': sum(1 for r in risks if r.zone == 'YELLOW'),
            'green': sum(1 for r in risks if r.zone == 'GREEN'),
        }

    def _generate_risk_list(self, risks: List[RiskItem]) -> str:
        """Genera lista HTML de riesgos"""
        # Ordenar por score (descendente)
        sorted_risks = sorted(risks, key=lambda r: r.risk_score, reverse=True)

        items_html = ""
        for risk in sorted_risks:
            zone_class = risk.zone.lower()
            items_html += f'''
                <li class="risk-item {zone_class}">
                    <div class="risk-info">
                        <div class="risk-name">{risk.id}: {risk.name}</div>
                        <div class="risk-meta">
                            Probabilidad: {self.probability_labels[risk.probability-1]} |
                            Impacto: {self.impact_labels[risk.impact-1]} |
                            Categoria: {risk.category} |
                            Owner: {risk.owner}
                        </div>
                    </div>
                    <div class="risk-score">{risk.risk_score}</div>
                </li>
            '''

        return items_html


def load_risks_from_json(filepath: Path) -> List[RiskItem]:
    """Carga riesgos desde archivo JSON"""
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)

    risks = []
    for item in data:
        risk = RiskItem(
            id=item.get('id', ''),
            name=item.get('name', ''),
            probability=item.get('probability', 1),
            impact=item.get('impact', 1),
            category=item.get('category', 'General'),
            owner=item.get('owner', 'Unassigned'),
            value=item.get('value', 0.0)
        )
        risks.append(risk)

    return risks


def main():
    """Funcion principal"""
    parser = argparse.ArgumentParser(
        description='SICA Risk Heatmap Generator - Genera mapas de calor de riesgo'
    )
    parser.add_argument(
        'input',
        type=str,
        help='Archivo JSON con datos de riesgos'
    )
    parser.add_argument(
        '--output',
        '-o',
        type=str,
        default='risk_heatmap.html',
        help='Archivo de salida HTML (default: risk_heatmap.html)'
    )
    parser.add_argument(
        '--title',
        '-t',
        type=str,
        default='Matriz de Riesgo SICA',
        help='Titulo del heatmap'
    )

    args = parser.parse_args()

    # Cargar riesgos
    logger.info(f"Cargando riesgos desde: {args.input}")
    risks = load_risks_from_json(Path(args.input))
    logger.info(f"Cargados {len(risks)} riesgos")

    # Generar heatmap
    generator = RiskHeatmapGenerator()
    html = generator.generate_html(risks, title=args.title)

    # Guardar
    output_path = Path(args.output)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html)

    logger.info(f"Heatmap generado: {output_path.absolute()}")


if __name__ == '__main__':
    main()
