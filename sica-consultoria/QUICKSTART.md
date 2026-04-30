# Guia de Inicio Rapido - SICA Framework

Bienvenido al Framework S-I-C-A de consultoria en ciberseguridad. Esta guia te ayudara a comenzar rapidamente.

---

## Estructura de Archivos

```
sica-consultoria/
├── Documentos Maestros/
│   ├── README.md                          ← Comienza aqui
│   ├── METODOLOGIA_SICA.md                ← Descripcion completa del framework
│   └── QUICKSTART.md                      ← Este archivo
│
├── Fase S - Security by Design/
│   ├── INVENTARIO_ACTIVOS_TEMPLATE.md     ← Plantilla de inventario
│   ├── STRIDE_TEMPLATE.md                 ← Plantilla de Threat Modeling
│   └── ISO27001_CONTROLS_CATALOG.md       ← Catalogo de 93 controles ISO 27001:2022
│
├── Fase I - Intelligence/
│   ├── CVE_ANALYSIS_FRAMEWORK.md          ← Framework de analisis CVE/NIST
│   ├── VULN_ANALYSIS_TEMPLATE.md        ← Plantilla de analisis de vulnerabilidades
│   └── RISK_MATRIX_FRAMEWORK.md          ← Framework de matriz de riesgos ISO 27005
│
├── Fase C - Cyber-Resilience/
│   ├── SCANNING_METHODOLOGY.md            ← Metodologia de escaneo
│   ├── ETHICAL_POC_GUIDELINES.md          ← Guia de PoC etico
│   └── REMEDIATION_FRAMEWORK.md          ← Framework de remediacion
│
├── Fase A - Accessibility/
│   ├── DASHBOARD_SPECIFICATIONS.md        ← Especificaciones de dashboards
│   ├── EXECUTIVE_REPORT_TEMPLATE.md     ← Plantilla de reporte ejecutivo
│   └── TECHNICAL_REPORT_TEMPLATE.md      ← Plantilla de reporte tecnico
│
├── Scripts y Automatizacion/
│   ├── nvd_cve_fetcher.py                ← Descarga CVEs de NVD
│   ├── vuln_report_parser.py             ← Parser de reportes Nessus/OpenVAS
│   ├── risk_heatmap_generator.py         ← Generador de heat maps
│   └── example_risks.json                ← Datos de ejemplo
│
└── Plantillas Operativas/
    └── CLIENT_ONBOARDING_CHECKLIST.md     ← Checklist de onboarding
```

---

## Primeros Pasos

### Paso 1: Entender el Framework (30 min)

1. Lee `README.md` para entender la vision general
2. Revisa `METODOLOGIA_SICA.md` para comprender las 4 fases
3. Familiarizate con la estructura de carpetas

### Paso 2: Preparar un Proyecto Cliente (1 hora)

Para cada nuevo cliente:

```bash
# 1. Crear estructura de proyecto cliente
mkdir -p 08_Client_Deliverables/[NOMBRE_CLIENTE]/{S,I,C,A}

# 2. Copiar plantillas relevantes
cp 05_Templates/02_Assessment_Forms/CLIENT_ONBOARDING_CHECKLIST.md \
   08_Client_Deliverables/[NOMBRE_CLIENTE]/

# 3. Completar onboarding checklist
# Abrir: 08_Client_Deliverables/[NOMBRE_CLIENTE]/CLIENT_ONBOARDING_CHECKLIST.md
```

### Paso 3: Ejecutar Fase S (2-3 dias)

1. **Inventario de Activos:**
   - Usar `INVENTARIO_ACTIVOS_TEMPLATE.md`
   - Entrevistar stakeholders
   - Mapear infraestructura

2. **Threat Modeling:**
   - Seleccionar metodo (STRIDE recomendado)
   - Usar `STRIDE_TEMPLATE.md`
   - Identificar amenazas

3. **ISO 27001 Gap Analysis:**
   - Revisar `ISO27001_CONTROLS_CATALOG.md`
   - Crear matriz de controles vs activos

### Paso 4: Ejecutar Fase I (2-3 dias)

1. **Inteligencia de Vulnerabilidades:**
   ```bash
   # Descargar CVEs recientes
   python 06_Scripts/01_Automation/nvd_cve_fetcher.py --days 7
   ```

2. **Analisis de Riesgo:**
   - Usar `RISK_MATRIX_FRAMEWORK.md`
   - Crear heat map con: `risk_heatmap_generator.py`

### Paso 5: Ejecutar Fase C (3-5 dias)

1. **Escaneo:**
   - Seguir `SCANNING_METHODOLOGY.md`
   - Ejecutar scans con Nessus/OpenVAS

2. **Parser de Resultados:**
   ```bash
   python 06_Scripts/02_Parsers/vuln_report_parser.py resultado_scan.nessus
   ```

3. **PoC Etico:** (Si autorizado)
   - Seguir `ETHICAL_POC_GUIDELINES.md`

### Paso 6: Ejecutar Fase A (2-3 dias)

1. **Crear Dashboards:**
   - Usar `DASHBOARD_SPECIFICATIONS.md`
   - Generar heat map de riesgo

2. **Reportes:**
   - Ejecutivo: `EXECUTIVE_REPORT_TEMPLATE.md`
   - Tecnico: `TECHNICAL_REPORT_TEMPLATE.md`

---

## Ejemplos de Uso

### Generar un Heat Map de Riesgo

```bash
# 1. Crear archivo de riesgos (ver example_risks.json para formato)
cp 06_Scripts/03_Visualization/example_risks.json mi_proyecto_riesgos.json

# 2. Editar con tus riesgos
# [Editar mi_proyecto_riesgos.json]

# 3. Generar heat map
python 06_Scripts/03_Visualization/risk_heatmap_generator.py \
    mi_proyecto_riesgos.json \
    --output heatmap_cliente.html \
    --title "Matriz de Riesgo - Cliente XYZ"

# 4. Abrir en navegador
open heatmap_cliente.html
```

### Descargar CVEs para Analisis

```bash
# Descargar CVEs de la ultima semana
python 06_Scripts/01_Automation/nvd_cve_fetcher.py --days 7

# Con API key de NVD (mas rapido)
python 06_Scripts/01_Automation/nvd_cve_fetcher.py \
    --days 7 \
    --api-key TU_API_KEY
```

### Parsear Reporte de Escaneo

```bash
# Parsear Nessus
python 06_Scripts/02_Parsers/vuln_report_parser.py \
    reporte_nessus.nessus \
    --format both \
    --output reporte_normalizado

# Genera: reporte_normalizado.json y reporte_normalizado.csv
```

---

## Checklist de Proyecto Tipico

### Semana 1: Descubrimiento y Planificacion

- [ ] Kickoff meeting con cliente
- [ ] Completar CLIENT_ONBOARDING_CHECKLIST
- [ ] Inventario de activos inicial
- [ ] Threat modeling (primera version)
- [ ] Definir alcance y ROE

### Semana 2: Evaluacion Tecnica

- [ ] Ejecutar escaneos de vulnerabilidad
- [ ] Analizar resultados
- [ ] Identificar riesgos criticos
- [ ] Desarrollar PoCs (si aplica)

### Semana 3: Analisis y Reporte

- [ ] Crear matriz de riesgos
- [ ] Generar heat maps
- [ ] Escribir reporte ejecutivo
- [ ] Escribir reporte tecnico
- [ ] Presentacion a C-Level

### Semana 4: Remediacion y Cierre

- [ ] Entregar plan de remediacion
- [ ] Soporte a implementacion
- [ ] Re-escaneo de validacion
- [ ] Cierre de proyecto

---

## Recursos Adicionales

### Fuentes de Inteligencia

| Fuente | URL | Uso |
|--------|-----|-----|
| NVD | https://nvd.nist.gov | CVEs oficiales |
| CISA KEV | https://cisa.gov/known-exploited | Vulnerabilidades explotadas |
| Exploit-DB | https://exploit-db.com | Exploits publicos |
| EPSS | https://first.org/epss | Probabilidad de explotacion |

### Herramientas Recomendadas

| Categoria | Herramientas |
|-----------|-------------|
| Escaneo | Nessus, OpenVAS, Nuclei |
| Web | Burp Suite, OWASP ZAP |
| Threat Modeling | Microsoft Threat Modeling Tool, OWASP Threat Dragon |
| Dashboards | Grafana, Tableau, PowerBI |

---

## Solucion de Problemas

### El script nvd_cve_fetcher.py da error de rate limit
```bash
# Solucion: Obtener API key gratuita de NVD
# Visitar: https://nvd.nist.gov/developers/request-an-api-key
# Usar: --api-key TU_KEY
```

### Parseo de reporte falla
```bash
# Verificar formato del archivo
# Soportado: .nessus (Nessus), .xml (OpenVAS)
# Si es otro formato, convertir primero
```

### Heat map no genera correctamente
```bash
# Verificar formato de JSON de entrada
# Usar example_risks.json como referencia
# Todos los campos son obligatorios
```

---

## Soporte y Contacto

Para preguntas, mejoras o reporte de issues:

- **Email:** consultoria@sica-security.com
- **Documentacion:** Ver METODOLOGIA_SICA.md
- **Actualizaciones:** Seguir repositorio

---

## Actualizaciones

Mantener el framework actualizado:

```bash
# Verificar version
cat README.md | grep "Version Actual"

# Actualizar scripts
# [Proceso de actualizacion especifico]
```

---

## Licencia

Uso autorizado para consultores certificados SICA y clientes con licencia activa.

---

*Guia de Inicio Rapido S-I-C-A v1.0*
*Cyber-Security & Intelligent Cloud Accessibility*
