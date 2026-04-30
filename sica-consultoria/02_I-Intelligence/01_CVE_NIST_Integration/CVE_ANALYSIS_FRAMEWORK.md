# Framework de Analisis CVE/NIST
## Fase I: Intelligence - Integracion de Fuentes de Inteligencia

---

## Vision General

Este framework establece el proceso sistematico para recopilar, analizar y contextualizar vulnerabilidades desde fuentes oficiales (NVD, CVE) con inteligencia de amenazas para generar priorizacion precisa basada en el contexto del cliente.

---

## Fuentes de Datos

### Oficiales (NIST/NVD)

| Fuente | URL | Actualizacion | Formato |
|--------|-----|---------------|---------|
| National Vulnerability Database | https://nvd.nist.gov | Cada 2 horas | JSON 1.1, XML |
| CVE List | https://cve.mitre.org | Diaria | Texto, XML |
| CPE Dictionary | https://nvd.nist.gov/products/cpe | Semanal | XML |
| CVSS v3.1 Calculator | https://www.first.org/cvss/calculator | - | Web/API |

### Complementarias

| Fuente | Descripcion | Uso |
|--------|-------------|-----|
| Exploit-DB | Base de exploits publicos | Validacion de explotabilidad |
| Metasploit | Framework de exploits | Pruebas de concepto |
| VulDB | Vulnerabilidades con explotacion real | Inteligencia de amenazas |
| CISA KEV | Known Exploited Vulnerabilities | Priorizacion urgente |
| Microsoft Security Response Center | Advisories de MS | Vuln especificas Windows |
| Vendor Advisories | Cisco, Oracle, Adobe, etc. | Contexto especifico |

---

## Proceso de Analisis CVE

### Paso 1: Recopilacion

```
FEED NVD (JSON 1.1 Schema)
    |
    v
[Descarga Incremental]
    |
    v
[Parseo y Normalizacion]
    |
    v
[Almacenamiento Local]
```

**Estructura de datos CVE (simplificada):**
```json
{
  "cve": {
    "id": "CVE-2024-XXXX",
    "sourceIdentifier": "cve@mitre.org",
    "published": "2024-01-15T00:00:00.000",
    "lastModified": "2024-01-20T00:00:00.000",
    "vulnStatus": "Analyzed",
    "descriptions": [...],
    "metrics": {
      "cvssMetricV31": [{
        "cvssData": {
          "baseScore": 9.8,
          "baseSeverity": "CRITICAL",
          "vectorString": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H"
        }
      }]
    },
    "weaknesses": [...],
    "configurations": [...],
    "references": [...]
  }
}
```

### Paso 2: Enriquecimiento

Para cada CVE, enriquecer con:

| Campo | Fuente | Descripcion |
|-------|--------|-------------|
| `exploit_available` | Exploit-DB, GitHub | Existe PoC publico? |
| `exploit_in_wild` | CISA KEV, VulDB | Esta siendo explotado activamente? |
| `epss_score` | FIRST EPSS | Probabilidad de explotacion (0-1) |
| `cwe_category` | MITRE CWE | Clasificacion de debilidad |
| `affected_products` | NVD CPE | Productos/Versiones afectados |
| `patch_available` | Vendor advisories | Existe parche oficial? |
| `workaround_available` | Vendor, Community | Existen mitigaciones temporales? |

### Paso 3: Contextualizacion al Cliente

**Matriz de Contextualizacion:**

| Factor | Valor | Multiplicador de Riesgo |
|--------|-------|------------------------|
| **Exposicion** | | |
| | Internet-facing | x1.5 |
| | DMZ | x1.3 |
| | Red corporativa | x1.1 |
| | Segmentado/Aislado | x0.8 |
| **Valor del Activo** | | |
| | Critico | x1.5 |
| | Alto | x1.3 |
| | Medio | x1.1 |
| | Bajo | x0.9 |
| **Controles Existentes** | | |
| | Ninguno efectivo | x1.5 |
| | Basicos | x1.2 |
| | Estandar (ISO 27001) | x1.0 |
| | Avanzados (Zero Trust) | x0.8 |
| **Explotabilidad** | | |
| | Exploit publico disponible | x1.5 |
| | CISA KEV | x2.0 |
| | Ransomware target | x1.8 |
| | Solo teoria | x0.7 |

### Paso 4: Calculo de Prioridad SICA

```
SICA_Score = CVSS_Base x Factor_Contexto x Factor_Explotabilidad

Donde:
- Factor_Contexto = Promedio ponderado de (Exposicion, Valor, Controles)
- Factor_Explotabilidad = Basado en EPSS + Existencia de exploits

Interpretacion del Score:
- 9.0 - 10.0: CRITICA (Accion inmediata - 24h)
- 7.0 - 8.9: ALTA (Accion urgente - 72h)
- 4.0 - 6.9: MEDIA (Accion planificada - 30 dias)
- 0.1 - 3.9: BAJA (Accion programada - 90 dias)
- 0.0: INFORMATIVO
```

---

## Clasificacion CWE (Common Weakness Enumeration)

### Top 25 CWE + Relevancia

| Rank | CWE | Nombre | Categoria | Frecuencia |
|------|-----|--------|-----------|------------|
| 1 | CWE-787 | Out-of-bounds Write | Memoria | Muy Alta |
| 2 | CWE-79 | XSS (Cross-site Scripting) | Web | Muy Alta |
| 3 | CWE-89 | SQL Injection | Inyeccion | Muy Alta |
| 4 | CWE-416 | Use After Free | Memoria | Alta |
| 5 | CWE-78 | OS Command Injection | Inyeccion | Alta |
| 6 | CWE-20 | Improper Input Validation | Validacion | Muy Alta |
| 7 | CWE-125 | Out-of-bounds Read | Memoria | Alta |
| 8 | CWE-22 | Path Traversal | Validacion | Alta |
| 9 | CWE-352 | CSRF | Web | Media |
| 10 | CWE-434 | Unrestricted File Upload | Validacion | Media |

### Mapeo CWE a Controles ISO 27001

| CWE | Control ISO 27001 | Descripcion del Control |
|-----|-------------------|------------------------|
| CWE-79 (XSS) | 8.26 | Desarrollo seguro de aplicaciones |
| CWE-89 (SQLi) | 8.26 | Desarrollo seguro de aplicaciones |
| CWE-78 (Command Injection) | 8.26 | Desarrollo seguro de aplicaciones |
| CWE-22 (Path Traversal) | 8.26 | Desarrollo seguro de aplicaciones |
| CWE-352 (CSRF) | 8.26 | Desarrollo seguro de aplicaciones |
| CWE-434 (File Upload) | 8.26 | Desarrollo seguro de aplicaciones |
| CWE-287 (Auth) | 8.5 | Autenticacion segura |
| CWE-862 (Autorizacion) | 8.7 | Control de acceso a informacion |
| CWE-798 (Hardcoded Credentials) | 8.5 | Seguridad de credenciales |
| CWE-311 (Missing Encryption) | 8.24 | Uso de criptografia |

---

## Casos Especiales de Priorizacion

### Vulnerabilidades CISA KEV (Known Exploited)

| Atributo | Valor |
|----------|-------|
| Prioridad | CRITICA (independiente de CVSS) |
| Tiempo de respuesta | 24-48 horas |
| Justificacion | Explotacion activa documentada |

### Vulnerabilidades Ransomware

Vulnerabilidades explotadas por familias de ransomware:
- ProxyShell (CVE-2021-34473, CVE-2021-34523, CVE-2021-31207)
- Log4Shell (CVE-2021-44228)
- Spring4Shell (CVE-2022-22965)
- MoveIt (CVE-2023-34362)

| Atributo | Valor |
|----------|-------|
| Prioridad | CRITICA si aplica al entorno |
| Tiempo de respuesta | Inmediata |
| Justificacion | Impacto financiero y reputacional catastrofico |

### Supply Chain Vulnerabilites

Vulnerabilidades en dependencias de terceros:

| Factor | Evaluacion |
|--------|------------|
| Profundidad de dependencia | Directa (nivel 1) vs Transitoria (nivel N) |
| Uso en codigo | Activo vs Potencial |
| Exposicion | Runtime vs Build-time |
| Impacto | RCE vs DoS vs Info Disclosure |

---

## Dashboard de Inteligencia

### Metricas Clave

| Metrica | Definicion | Target |
|---------|------------|--------|
| CVEs por dia | Promedio de nuevas vulnerabilidades diarias | - |
| Critical CVEs % | Porcentaje de CVEs criticas | < 5% |
| Exploited in Wild % | CVEs con explotacion activa | < 1% |
| Avg Time to Patch | Tiempo promedio desde CVE a parche | < 30 dias |
| Coverage % | Activos escaneados vs inventario total | > 95% |

### Alertas Automaticas

| Condicion | Accion | Canal |
|-----------|--------|-------|
| CVE con CISA KEV afecta activo cliente | Alerta inmediata | Email + SMS |
| CVE Critica con exploit publico | Alerta alta prioridad | Email |
| CVE en tecnologia critica del cliente | Notificacion diaria | Email |
| Cambio de severidad CVE existente | Alerta de revision | Dashboard |

---

## Proceso de Inteligencia Continua

```
Ciclo Diario:
=============

06:00 - Descarga feed NVD
    |
    v
06:15 - Filtrado por tecnologias del cliente
    |
    v
06:30 - Enriquecimiento con fuentes externas
    |
    v
06:45 - Calculo SICA Score contextualizado
    |
    v
07:00 - Generacion de alertas y reportes
    |
    v
07:30 - Revision por analista (validacion)
    |
    v
08:00 - Distribucion a stakeholders
```

---

## Formatos de Reporte

### Reporte Diario de Inteligencia

```
SICA DAILY INTELLIGENCE BRIEF
============================
Fecha: YYYY-MM-DD
Analista: [Nombre]

RESUMEN EJECUTIVO
-----------------
- Nuevas vulnerabilidades: XX
- Criticas (>9.0): X
- Con exploit publico: X
- CISA KEV: X
- Que afectan al cliente: X

VULNERABILIDADES REQUEREN ATENCION INMEDIATA
----------------------------------------------
1. CVE-XXXX-XXXX - [Nombre] - SICA Score: X.X
   - Producto: [Nombre Producto] v[X.X]
   - Riesgo: [Descripcion]
   - Accion recomendada: [Accion]
   - Timeline: [Fecha limite]

2. ...

VULNERABILIDADES A MONITOREAR
-------------------------------
[Tabla con vulnerabilidades de prioridad media/baja]

TRENDS DE LA SEMANA
-------------------
- Categorias CWE mas frecuentes
- Productos con mas vulnerabilidades
- Comparativa con semana anterior
```

---

## Herramientas Recomendadas

| Uso | Herramienta | Tipo | Notas |
|-----|-------------|------|-------|
| Feed CVE | NVD API | Oficial | JSON 1.1, Rate limit 10s/req |
| Scraping | cve-search | Open Source | Python, autocontenido |
| Dashboard | Grafana + PostgreSQL | Open Source | Visualizacion |
| Alerting | TheHive / Cortex | Open Source | SOAR integration |
| Intel | MISP | Open Source | Threat intel sharing |

---

## Referencias

- NIST NVD: https://nvd.nist.gov
- CVE Program: https://cve.mitre.org
- CVSS v3.1: https://www.first.org/cvss/v3.1/specification-document
- CWE: https://cwe.mitre.org
- EPSS: https://www.first.org/epss/
- CISA KEV: https://www.cisa.gov/known-exploited-vulnerabilities-catalog

---

*Framework CVE/NIST S-I-C-A v1.0*
