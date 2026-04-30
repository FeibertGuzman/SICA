# Metodologia de Escaneo de Vulnerabilidades
## Fase C: Cyber-Resilience - Evaluacion Tecnica

---

## Alcance y Objetivos

### Objetivos del Escaneo

| Objetivo | Descripcion | Metrica de Exito |
|----------|-------------|------------------|
| Identificacion | Detectar vulnerabilidades conocidas | Cobertura > 95% |
| Clasificacion | Categorizar por severidad | Precision > 90% |
| Validacion | Confirmar hallazgos criticos | Falsos positivos < 5% |
| Baseline | Establecer linea base de seguridad | Documentacion completa |

### Tipos de Escaneo

| Tipo | Descripcion | Casos de Uso |
|------|-------------|--------------|
| **Externo** | Desde Internet hacia activos publicos | Exposicion publica, perimeter security |
| **Interno** | Desde red corporativa hacia activos internos | Postura interna, lateral movement |
| **Autenticado** | Con credenciales validas | Profundidad de analisis, compliance |
| **No Autenticado** | Sin credenciales (black box) | Simulacion atacante externo |
| **Web** | Enfocado en aplicaciones web | OWASP Top 10, APIs |
| **Infraestructura** | Servicios, puertos, protocolos | Exposicion de superficie |
| **Credenciales** | Fuerza bruta, credenciales debiles | Password policy |
| **Configuracion** | Validacion de hardening | CIS Benchmarks, PCI DSS |

---

## Planificacion del Escaneo

### Pre-Escaneo (Fase de Preparacion)

#### Checklist Pre-escaneo

| Item | Estado | Responsable | Fecha |
|------|--------|-------------|-------|
| Autorizacion escrita del cliente | [ ] Pendiente [ ] Completo | | |
| Alcance definido y documentado | [ ] Pendiente [ ] Completo | | |
| Inventario de activos validado | [ ] Pendiente [ ] Completo | | |
| Ventana de mantenimiento coordinada | [ ] Pendiente [ ] Completo | | |
| Contactos de escalado identificados | [ ] Pendiente [ ] Completo | | |
| Backups verificados | [ ] Pendiente [ ] Completo | | |
| Exclusiones definidas | [ ] Pendiente [ ] Completo | | |
| Credenciales de escaneo provisionadas | [ ] Pendiente [ ] Completo | | |
| Reglas de firewall configuradas | [ ] Pendiente [ ] Completo | | |
| Equipos de monitoreo notificados | [ ] Pendiente [ ] Completo | | |

#### Definicion de Alcance

```
FORMATO DE ALCANCE
==================

Incluido:
- [ ] Todos los activos de red
- [ ] Rangos IP especificos: ________________
- [ ] Aplicaciones web: ________________
- [ ] Sistemas cloud: ________________
- [ ] Redes internas especificas: ________________

Excluido:
- [ ] Ninguno
- [ ] Sistemas legacy sensibles: ________________
- [ ] Ambientes de produccion criticos: ________________
- [ ] Equipos IoT/OT: ________________
- [ ] Sistemas de terceros: ________________

Limitaciones:
- Ventana horaria: ________________
- Rate limiting: ________________
- Exclusion de checks intrusivos: [ ] Si [ ] No
```

---

## Configuracion de Herramientas

### OpenVAS / Greenbone

```xml
CONFIGURACION RECOMENDADA
=========================

Policy: Full and Fast Ultimate

Scan Config:
- Port List: All TCP and Nmap Top 100 UDP
- Alive Test: Scan Config Default
- Auto Discovery: Yes

Scanner Preferences:
- max_checks: 4 (parallel checks)
- max_hosts: 20 (parallel hosts)
- timeout: 30 minutes per check

Credentials (si aplica):
- SSH: username/password or key
- SMB: Windows domain credentials
- ESXi: VMware credentials
- SNMP: Community strings

Report Format:
- XML (completo)
- PDF (ejecutivo)
- CSV (analisis)
```

### Nessus Professional

```
POLICY CONFIGURATION
====================

Template: Advanced Network Scan

Settings:
- Port Scan Range: Default
- Discovery: Common ports + Ping
- Assessment: Default
- Report: Template completo
- Performance: Normal scan

Credentials:
- SSH (su/sudo/su+sudo): [ ]
- Windows: [ ]
- Database: [ ]
- HTTP: [ ]

Plugins:
- Enable all (except DoS - require autorizacion)
- Critical/High/Medium/Low/Info: Todos

Compliance Checks (si aplica):
- [ ] CIS Benchmarks
- [ ] PCI DSS
- [ ] DISA STIG
- [ ] HIPAA
- [ ] Custom
```

### Nuclei

```yaml
# nuclei-config.yaml
templates:
  - path: nuclei-templates/
    tags:
      - critical
      - high
      - cvss-critical
      - cve
      - exposures
      - misconfiguration
  
rate-limit: 150
concurrency: 25

output:
  - json
  - markdown

exclude-templates:
  - intrusive/  # Excluir checks intrusivos sin autorizacion
```

---

## Ejecucion del Escaneo

### Fases del Escaneo

#### Fase 1: Discovery (Descubrimiento)

```
ACTIVIDADES:
- Host discovery (ping sweep)
- Port scanning (TCP/UDP)
- Service enumeration
- OS fingerprinting

HERRAMIENTAS:
- nmap -sn (ping sweep)
- nmap -sS -sU (port scan)
- masscan (high-speed discovery)

ENTREGABLE:
- Lista de hosts activos
- Puertos abiertos por host
- Servicios detectados
```

#### Fase 2: Enumeration (Enumeracion)

```
ACTIVIDADES:
- Identificacion de versiones
- Banner grabbing
- Enumeracion de usuarios/shares
- Enumeracion de aplicaciones web

HERRAMIENTAS:
- nmap -sV -A (version detection)
- enum4linux (Windows enumeration)
- snmpwalk (SNMP enumeration)
- nikdir/dirb (web enumeration)

ENTREGABLE:
- Matriz de servicios/versiones
- Lista de aplicaciones web
- Recursos compartidos descubiertos
```

#### Fase 3: Vulnerability Scanning

```
ACTIVIDADES:
- Plugin-based vulnerability detection
- Configuration auditing
- Compliance checking
- Web vulnerability scanning

HERRAMIENTAS:
- OpenVAS/Greenbone
- Nessus
- OWASP ZAP (web)
- Nikto (web)
- SQLMap (database)

ENTREGABLE:
- Reporte raw de vulnerabilidades
- Evidencia de cada hallazgo
- Configuraciones auditadas
```

#### Fase 4: Credential Testing (si autorizado)

```
ACTIVIDADES:
- Fuerza bruta controlada
- Testing de credenciales por defecto
- Password spraying (si aplica)

HERRAMIENTAS:
- hydra
- medusa
- crackmapexec

PRECAUCIONES:
- Solo con autorizacion explicita
- Limitar intentos para evitar bloqueos
- Usar diccionarios controlados
- Monitorear bloqueos de cuentas

ENTREGABLE:
- Lista de credenciales debiles encontradas
- Recomendaciones de fortalecimiento
```

---

## Gestion del Escaneo

### Monitoreo en Tiempo Real

| Metrica | Herramienta | Umbral de Alerta |
|---------|-------------|------------------|
| CPU/RAM del scanner | top/htop | > 80% |
| Tráfico de red | iftop | Patron anomalo |
| Hosts no responden | logs | > 10% |
| Errores de autenticacion | logs | > 50/hr |

### Manejo de Problemas

| Problema | Causa Probable | Solucion |
|----------|---------------|----------|
| Hosts caense | Escaneo agresivo | Reducir concurrencia |
| Altos falsos positivos | Version detection erronea | Validacion manual |
| Autenticacion falla | Credenciales expiradas | Verificar/renovar |
| Escaneo muy lento | Red lenta/firewall | Ajustar timeouts |
| Proteccion IPS/IDS | Bloqueo por rate | Whitelist scanner IP |

---

## Post-Escaneo

### Validacion de Resultados

#### Proceso de Depuracion

```
PASO 1: Normalizacion
- Consolidar reportes de multiples herramientas
- Eliminar duplicados
- Normalizar severidades (CVSS v3.1)

PASO 2: Validacion Tecnica
- Verificar falsos positivos (confirmacion manual)
- Identificar falsos negativos (revision complementaria)
- Validar hallazgos criticos (confirmacion doble)

PASO 3: Contextualizacion
- Evaluar aplicabilidad al activo
- Considerar controles compensatorios
- Ajustar severidad por contexto

PASO 4: Enriquecimiento
- Agregar CVE/CWE asociados
- Identificar exploits disponibles
- Mapear a controles ISO 27001
```

### Documentacion de Resultados

| Campo | Descripcion |
|-------|-------------|
| ID | Identificador unico |
| Titulo | Nombre descriptivo |
| Descripcion | Explicacion tecnica |
| Evidencia | Screenshots, output |
| Severidad | CVSS v3.1 score |
| Impacto | Analisis de negocio |
| Remediacion | Pasos especificos |
| Referencias | CVE, CWE, advisories |

---

## Entregables del Escaneo

### Reporte Ejecutivo

```
1. RESUMEN EJECUTIVO
   - Score de postura de seguridad
   - Distribucion de vulnerabilidades
   - Comparativa con industria
   - Recomendaciones prioritarias

2. HEAT MAP DE RIESGO
   - Visualizacion de riesgos por activo
   - Zonas criticas identificadas

3. METRICAS CLAVE
   - Cobertura del escaneo
   - Promedio CVSS
   - Time to remediate promedio
```

### Reporte Tecnico

```
1. DETALLE POR VULNERABILIDAD
   - Listado completo con evidencia
   - Pasos de remediacion
   - Referencias externas

2. INFORMACION POR HOST
   - Resumen por sistema
   - Top vulnerabilidades
   - Recomendaciones especificas

3. APENDICES
   - Raw output de herramientas
   - Listado de plugins usados
   - Configuracion del escaneo
```

---

## Buenas Practicas

### Seguridad del Escaneo

- [ ] Ejecutar desde red segura/administrativa
- [ ] Usar VPN dedicada si escaneo externo
- [ ] Encriptar reportes en transito y reposo
- [ ] Limitar acceso a reportes (need-to-know)
- [ ] Retencion segun politica (tipicamente 1-3 años)

### Etica y Legalidad

- [ ] Autorizacion escrita SIEMPRE
- [ ] Alcance claramente definido
- [ ] Respetar horarios de ventana
- [ ] Notificar antes/después
- [ ] Manejo responsable de datos

### Optimizacion

- [ ] Programar escaneos regulares
- [ ] Mantener actualizadas las firmas
- [ ] Calibrar politicas por entorno
- [ ] Automatizar reporting
- [ ] Integrar con ticketing system

---

## Herramientas y Alternativas

| Categoria | Herramienta | Tipo | Notas |
|-----------|-------------|------|-------|
| Escaneo General | Nessus | Comercial | Standard de industria |
| | OpenVAS | Open Source | Gratuito, robusto |
| | Nexpose | Comercial | Enterprise |
| | Qualys | Cloud | SaaS |
| Escaneo Web | Burp Suite | Comercial | Profesional |
| | OWASP ZAP | Open Source | Gratuito |
| | Nikto | Open Source | CLI rapido |
| Escaneo Cloud | Prowler | Open Source | AWS |
| | ScoutSuite | Open Source | Multi-cloud |
| | CloudSploit | Open Source | Multi-cloud |
| Contenedores | Trivy | Open Source | Imagenes/contenedores |
| | Clair | Open Source | Imagenes |
| Codigo | SonarQube | Open Source | SAST |
| | Semgrep | Open Source | Ligero |

---

*Metodologia de Escaneo S-I-C-A v1.0*
