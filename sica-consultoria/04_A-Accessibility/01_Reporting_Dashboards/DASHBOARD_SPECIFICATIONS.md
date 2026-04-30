# Especificaciones de Dashboards y Visualizaciones
## Fase A: Accessibility - Comunicacion Efectiva del Riesgo

---

## Filosofia de Visualizacion

### Principios S-I-C-A para Dashboards

| Principio | Descripcion | Implementacion |
|-----------|-------------|--------------|
| **Simplificacion** | Complejidad reducida sin perder precision | Agregacion inteligente de datos |
| **Contextualizacion** | Datos relevantes al receptor | Segmentacion por audiencia |
| **Accionable** | Insights conducen a decisiones | Recomendaciones claras |
| **Tiempo-real** | Informacion actualizada | Automatizacion de feeds |

### Niveles de Dashboard

```
PIRAMIDE DE DASHBOARDS
======================

                    /\
                   /  \     NIVEL 1: EJECUTIVO
                  / [] \    (C-Level, Board)
                 /------\   KPIs estrategicos, heat maps
                /        \
               / []  []   \ NIVEL 2: TACTICO
              /            \ (Managers, CISO)
             /--------------\ Metricas operacionales
            /                \
           / []  []  []  []   \ NIVEL 3: OPERATIVO/TACTICO
          /                    \ (Analistas, Equipos TI)
         /----------------------\ Detalles tecnicos
        /                        \
       / []  []  []  []  []  []   \ NIVEL 4: TECNICO
      /                            \ (Ingenieros, SOC)
     /------------------------------\ Logs, queries, drill-down
```

---

## Dashboard Ejecutivo (Nivel 1)

### Audiencia
- CEO, CFO, Board of Directors
- Comite de Riesgo Corporativo
- Auditores Externos (alto nivel)

### Objetivos
1. Entender postura de seguridad en 30 segundos
2. Comparar con benchmark de industria
3. Identificar decisiones criticas pendientes
4. Cumplimiento de requisitos regulatorios

### Especificaciones Visuales

#### 1. Security Posture Score

```
DISEnO: Score Circular / Gauge
RANGO: 0-100
COLORES:
- 80-100: Verde (#28a745) - Excelente
- 60-79: Amarillo (#ffc107) - Aceptable
- 40-59: Naranja (#fd7e14) - Requiere atencion
- 0-39: Rojo (#dc3545) - Critico

CALCULO:
Score = 100 - (
  (Criticas * 10) +
  (Altas * 5) +
  (Medias * 2) +
  (Bajas * 0.5) +
  (Riesgos abiertos * factor)
) / TotalActivos * normalizacion

COMPONENTES:
- Score actual vs periodo anterior (flecha up/down)
- Tendencia 6 meses (sparkline)
- Benchmark industria (linea de referencia)
```

#### 2. Risk Heat Map (Mapa de Calor)

```
DIMENSIONES: 600x400px
EJE X: Impacto (Bajo <-> Catastrofico)
EJE Y: Probabilidad (Remota <-> Casi Segura)

ELEMENTOS:
- Grid de fondo con gradiente de colores
- Burbujas representando riesgos
  * Tamaño = Valor del activo
  * Color = Zona (Verde/Amarillo/Rojo)
  * Etiqueta: ID del riesgo
- Leyenda explicativa
- Contador de riesgos por zona

INTERACTIVIDAD:
- Hover: Detalle del riesgo
- Click: Drill-down al riesgo especifico
```

#### 3. Vulnerability Trend

```
TIPO: Line Chart / Area Chart
PERIODO: Ultimos 12 meses
SERIES:
- Linea solida: Vulnerabilidades criticas
- Linea dashed: Vulnerabilidades altas
- Linea dotted: Total de vulnerabilidades
- Area sombreada: Objetivo de remediacion

ANOTACIONES:
- Eventos significativos (escaneo, proyecto de hardening)
- Metas de reduccion
- Picos anomalos
```

#### 4. Top Risk Indicators (Tarjetas)

```
DISEnO: 4-6 tarjetas en fila
CONTENIDO POR TARJETA:
- Icono representativo
- Metrica principal (numero grande)
- Label descriptivo
- Tendencia (% vs mes anterior)
- Color de alerta si aplica

EJEMPLOS:
[Icono]  3       [Icono]  12d
         Criticas          MTTR
         Vulnerabilidades  Promedio
         [Rojo]            [Amarillo]

[Icono]  94%     [Icono]  0
         Cobertura         Brechas
         Escaneo           Confirmadas
         [Verde]           [Verde]
```

---

## Dashboard Tactico (Nivel 2)

### Audiencia
- CISO, Security Managers
- IT Managers
- Compliance Officers

### Objetivos
1. Monitorear operacion de seguridad
2. Gestionar backlog de vulnerabilidades
3. Asignar recursos efectivamente
4. Trackear SLAs de remediacion

### Componentes Principales

#### 1. Vulnerability Summary Matrix

```
TIPO: Tabla pivot / Matriz
FILAS: Tecnologia/Sistema
COLUMNAS: Severidad (Critica, Alta, Media, Baja)
CELDA: Numero de vulnerabilidades
FORMATO:
- Numero con color de fondo segun severidad
- Click para drill-down
- Total por fila/columna

EJEMPLO:
                    Crit  High  Med  Low  Total
Windows Servers     [3]   [12]  [45] [89]  149
Linux Servers       [0]   [5]   [23] [34]  62
Web Applications    [1]   [8]   [15] [22]  46
Network Devices     [0]   [2]   [8]  [15]  25
```

#### 2. SLA Compliance Tracker

```
TIPO: Bullet Chart / Progress bars
METRICAS:
- Criticas: [##########    ] 73% < 7 dias
- Altas:    [########      ] 65% < 30 dias
- Medias:   [####          ] 42% < 90 dias

UMBRALES:
- Rojo: < 70% cumplimiento
- Amarillo: 70-90%
- Verde: > 90%

FILTROS:
- Por equipo responsable
- Por tecnologia
- Por severidad
```

#### 3. Aging Analysis

```
TIPO: Histogram / Bar Chart
EJE X: Rangos de tiempo (0-30d, 30-60d, 60-90d, 90-180d, 180d+)
EJE Y: Cantidad de vulnerabilidades
SERIES: Por severidad (stacked)

ALERTAS:
- Resaltar barras con vulnerabilidades viejas
- Indicador de deuda tecnica de seguridad
```

#### 4. Top 10 Vulnerabilities by Risk

```
TIPO: Lista ordenada / Ranking
COLUMNAS:
- Rank
- CVE / ID
- Titulo
- CVSS
- Sistemas afectados
- Dias abierta
- Owner
- Accion (boton)

DESTACAR:
- Riesgos con exploits publicos (icono warning)
- CISA KEV (badge especial)
- Vencidas SLA (fondo rojo)
```

---

## Dashboard Operativo (Nivel 3)

### Audiencia
- Security Analysts
- System Administrators
- DevOps Engineers

### Objetivos
1. Acceso a detalles tecnicos
2. Acciones de remediacion
3. Validacion de fixes
4. Investigacion de vulnerabilidades

### Componentes

#### 1. Vulnerability Explorer

```
TIPO: Tabla interactiva con filtros
COLUMNAS CONFIGURABLES:
- ID, CVE, Titulo, Descripcion
- Host, IP, Puerto, Servicio
- CVSS, SICA Score
- Estado, Owner, Fecha
- Acciones

FILTROS:
- Rango de fechas
- Severidad multi-select
- Tecnologia
- Estado (Abierta/Cerrada/Exceptuada)
- Owner
- Texto libre (busqueda)

ACCIONES RAPIDAS:
- Asignar owner
- Cambiar estado
- Ver detalle
- Ver evidencia
- Crear ticket
```

#### 2. Asset Inventory View

```
TIPO: Tree view / List view alternable
ESTRUCTURA:
- Por ubicacion / Segmento
  - Por tipo de activo
    - Por sistema
      - Vulnerabilidades del sistema

DETALLES:
- Score de riesgo por activo
- Ultimo escaneo
- Vulnerabilidades count
- Compliance status
```

#### 3. Scan Results Timeline

```
TIPO: Timeline vertical
EVENTOS:
- Escaneos programados
- Escaneos ad-hoc
- Cambios de configuracion
- Remediaciones
- Re-escaneos

DETALLE:
- Fecha/hora
- Tipo
- Resultado
- Analista
- Link a reporte
```

---

## Especificaciones Tecnicas

### Stack Tecnologico Recomendado

| Componente | Opcion Open Source | Opcion Enterprise |
|------------|-------------------|-------------------|
| Dashboard | Grafana | Tableau, PowerBI |
| Backend | PostgreSQL + REST API | Splunk, Sentinel |
| Visualizacion | D3.js, Chart.js | - |
| Automatizacion | Python + Airflow | ServiceNow |

### Esquema de Colores SICA

```css
/* Colores de Severidad */
--critical: #dc3545;    /* Rojo */
--high: #fd7e14;        /* Naranja */
--medium: #ffc107;      /* Amarillo */
--low: #17a2b8;         /* Info/Cyan */
--info: #6c757d;        /* Gris */

/* Estados */
--success: #28a745;     /* Verde */
--warning: #ffc107;     /* Amarillo */
--danger: #dc3545;      /* Rojo */
--open: #dc3545;        /* Rojo */
--closed: #28a745;      /* Verde */
--exception: #6f42c1;   /* Purpura */

/* Fondos */
--bg-dark: #1a1a2e;
--bg-card: #16213e;
--bg-light: #0f3460;
```

### Formato de Datos

```json
// Ejemplo de estructura de datos para dashboard
{
  "dashboard_data": {
    "generated_at": "2024-01-15T10:00:00Z",
    "client": "Universidad XYZ",
    "executive_summary": {
      "security_score": 72,
      "score_trend": -5,
      "total_vulnerabilities": 156,
      "by_severity": {
        "critical": 3,
        "high": 12,
        "medium": 45,
        "low": 89,
        "info": 7
      }
    },
    "risk_matrix": [
      {
        "id": "RISK-001",
        "name": "Ransomware vulnerable systems",
        "probability": 4,
        "impact": 5,
        "value": 850000,
        "zone": "red"
      }
    ],
    "trend_data": [
      {
        "month": "2023-07",
        "critical": 5,
        "high": 15,
        "total": 180
      }
    ],
    "sla_compliance": {
      "critical": {
        "target": 7,
        "actual_avg": 12,
        "compliance_pct": 73
      }
    }
  }
}
```

---

## Reportes Programados

### Reporte Diario (Automatizado)

```
DESTINATARIOS: SOC, Security Managers
HORA: 08:00 AM
CONTENIDO:
- Nuevas vulnerabilidades criticas (desde ultimo reporte)
- Cambios en CISA KEV que afectan activos cliente
- SLA breaches del dia
- Metricas resumidas

FORMATO: Email + Link a dashboard
```

### Reporte Semanal

```
DESTINATARIOS: CISO, Security Team
HORA: Lunes 09:00 AM
CONTENIDO:
- Resumen ejecutivo
- Vulnerabilidades abiertas/cerradas esta semana
- Top 10 riesgos
- Metricas de remediacion
- Proximas actividades planificadas

FORMATO: PDF + Presentacion
```

### Reporte Mensual

```
DESTINATARIOS: Ejecutivos, Board (resumen)
CONTENIDO:
- Postura de seguridad vs mes anterior
- Cumplimiento de SLAs
- Benchmarking industria
- Tendencias y analisis
- Roadmap proximo mes
- ROI de iniciativas de seguridad

FORMATO: PDF ejecutivo + Anexo tecnico
```

---

## Buenas Practicas de Visualizacion

### Do's

✅ Usar colores consistentemente (rojo = malo, verde = bueno)
✅ Limitar a 5-7 metricas por dashboard
✅ Proveer contexto (comparativas, benchmarks)
✅ Hacer dashboards interactivos (drill-down)
✅ Optimizar para carga rapida (< 3 segundos)
✅ Incluir timestamps de ultima actualizacion
✅ Disenar para accesibilidad (contraste, fuentes)

### Don'ts

❌ Saturar con demasiada informacion
❌ Usar 3D o efectos visuales innecesarios
❌ Mostrar datos sin contexto
❌ Ignorar mobile/responsive
❌ Dejar dashboards sin actualizar
❌ Usar jerga tecnica sin explicacion (en dashboards ejecutivos)

---

## Plantillas de Dashboard

### Plantilla Ejecutivo (PDF)

```
[HEADER]
Logo SICA | Reporte de Postura de Seguridad | Fecha | Cliente

[PAGINA 1 - RESUMEN]
- Security Score con gauge
- Heat map de riesgos
- 4-6 KPI cards
- Tendencia 6 meses

[PAGINA 2 - ANALISIS]
- Distribucion por severidad (pie chart)
- Top 10 vulnerabilidades criticas
- Comparativa vs industria
- Recomendaciones prioritarias

[PAGINA 3 - ROADMAP]
- Timeline de remediacion
- Metricas SLA
- Proximos hitos
```

---

*Especificaciones de Dashboards S-I-C-A v1.0*
