# Catalogo de Controles ISO/IEC 27001:2022
## Fase S: Security by Design - Mapeo de Controles a Vulnerabilidades

---

## Estructura de Controles ISO 27001:2022

El estandar ISO/IEC 27001:2022 contiene **93 controles** organizados en **4 categorias**:

| Categoria | Numero de Controles | Enfoque |
|-----------|-------------------|---------|
| A.5 - Controles Organizacionales | 37 | Gobernanza, politicas, roles |
| A.6 - Controles de Personas | 8 | Recursos humanos, concientizacion |
| A.7 - Controles Fisicos | 14 | Seguridad perimetral, instalaciones |
| A.8 - Controles Tecnologicos | 34 | Sistemas, redes, criptografia |

---

## Categoria A: Controles Organizacionales (A.5)

### A.5.1 Politicas para la Seguridad de la Informacion

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 5.1 | Politicas de seguridad de la informacion | Establecer direccion y soporte | Falta de gobernanza, inconsistencias de seguridad |
| 5.2 | Revision de las politicas de seguridad de la informacion | Asegurar continua adecuacion | Politicas desactualizadas, brechas de compliance |

### A.5.2 Seguridad de la Informacion y Roles Responsabilidades

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 5.3 | Roles y responsabilidades de seguridad de la informacion | Asignar responsabilidades | Ambiguedad de responsabilidad, incidentes no gestionados |
| 5.4 | Responsabilidades de los comites de seguridad | Coordinar seguridad | Falta de direccion estrategica |

### A.5.3 Segregacion de Deberes

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 5.4 | Segregacion de deberes | Reducir riesgo de fraude y error | Abuso de privilegios, fraudes internos |

### A.5.4 Gestion de Responsabilidades

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 5.5 | Gestion de responsabilidades | Proteger activos de la organizacion | Activos no protegidos, responsabilidad no asignada |

### A.5.5 Seguridad en la Gestion de Secretos de Autenticacion

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 5.6 | Secretos de autenticacion | Gestion segura de credenciales | Credenciales debiles, contrasenas por defecto, credential stuffing |

### A.5.6 Acuerdos de Confidencialidad o No-Divulgacion

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 5.7 | Acuerdos de confidencialidad | Proteger informacion | Fuga de informacion, competencia desleal |

### A.5.7 Trabajo Remoto

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 5.8 | Trabajo remoto | Asegurar trabajo fuera de instalaciones | Exposicion de endpoints, VPN insegura, Shadow IT |

### A.5.8 Terminacion y Cambio de Empleo

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 5.9 | Terminacion de empleo | Proteger intereses organizacion | Acceso no revocado, venganza de insider |
| 5.10 | Cambio de responsabilidades de empleo | Ajustar derechos de acceso | Privilegios no actualizados, acceso innecesario |

### A.5.9 Lineamientos de Seguridad para Trabajos Fuera de las Instalaciones

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 5.11 | Trabajo fuera de instalaciones | Proteger informacion fuera de sitio | Perdida de dispositivos, WiFi insegura |

### A.5.10 Informacion de Intercambio

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 5.12 | Acuerdos de intercambio de informacion | Proteger intercambios con terceros | Data leakage, terceros no confiables |
| 5.13 | Transferencia de informacion | Mantener seguridad en transferencias | Exfiltracion, interceptacion |

### A.5.11 Gestion de Eventos de Seguridad de la Informacion

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 5.24 | Gestion de eventos de seguridad | Gestionar eventos consistentemente | Incidentes no detectados, respuesta tardia |
| 5.25 | Assessment y decision sobre eventos | Evaluar y decidir sobre eventos | Triage inefectivo, escalar mal |
| 5.26 | Respuesta a incidentes de seguridad de la informacion | Responder a incidentes | Respuesta caotica, no contencion |
| 5.27 | Aprendizaje de los incidentes de seguridad de la informacion | Mejorar desde incidentes | Repeticion de incidentes |
| 5.28 | Recoleccion de evidencia | Obtener evidencia forense | Evidencia perdida, no admisible |

### A.5.12 Gestion de la Continuidad de la Seguridad de la Informacion

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 5.29 | Disponibilidad de las instalaciones de procesamiento de informacion | Asegurar disponibilidad | Puntos unicos de fallo, downtime extendido |

### A.5.13 Cumplimiento

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 5.30 | Cumplimiento de requisitos legales y contractuales | Cumplir obligaciones | Sanciones legales, multas, perdida de contratos |
| 5.31 | Politicas y normas para el uso de la criptografia | Controlar uso de criptografia | Cifrado debil, compliance fallido |

---

## Categoria B: Controles de Personas (A.6)

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 6.1 | Screening | Verificar antecedentes | Insider threats, personal no confiable |
| 6.2 | Terminos y condiciones de empleo | Definir responsabilidades | Expectativas no claras |
| 6.3 | Concientizacion, educacion y entrenamiento | Capacitar en seguridad | Errores humanos, phishing |
| 6.4 | Proceso disciplinario | Responder a incumplimientos | Incumplimiento repetido |
| 6.5 | Responsabilidades tras la terminacion | Proteger despues de salida | Robo de IP, acceso post-empleo |
| 6.6 | Acuerdos de confidencialidad o no divulgacion | Proteger informacion sensible | Fuga de secretos comerciales |
| 6.7 | Trabajo remoto | Asegurar trabajo remoto | Exposicion, dispositivos inseguros |
| 6.8 | Reporte de eventos de seguridad de la informacion | Facilitar reporte | Eventos no reportados, cultura del silencio |

---

## Categoria C: Controles Fisicos (A.7)

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 7.1 | Perimetros de seguridad fisica | Definir fronteras de seguridad | Acceso no autorizado |
| 7.2 | Controles de entrada fisica | Controlar acceso fisico | Tailgating, acceso sin badge |
| 7.3 | Seguridad de oficinas, cuartos e instalaciones | Proteger areas | Robo, acceso a areas restringidas |
| 7.4 | Proteccion contra amenazas fisicas y ambientales | Proteger contra desastres | Incendio, inundacion, fallo HVAC |
| 7.5 | Trabajo en areas seguras | Proteger areas sensibles | Acceso no autorizado, visual hacking |
| 7.6 | Zonas de acceso publico | Seguridad en areas publicas | Escuchas, visualizacion de pantallas |
| 7.7 | Ubicacion y proteccion de equipos | Proteger hardware | Robo, danos fisicos |
| 7.8 | Seguridad de los activos fuera de las instalaciones | Proteger activos moviles | Perdida, robo de laptops |
| 7.9 | Medios de almacenamiento | Proteger medios | Perdida de datos, disposal inseguro |
| 7.10 | Informacion de cableado | Proteger infraestructura de cableado | Interceptacion, sabotaje |
| 7.11 | Soporte de utilidades | Asegurar servicios | Interrupcion de energia, agua |
| 7.12 | Seguridad del cableado | Proteger cables | Interceptacion, danos |
| 7.13 | Mantenimiento de los equipos | Asegurar funcionamiento | Fallos por falta de mantenimiento |
| 7.14 | Eliminacion segura o reutilizacion de equipos | Destruir datos en disposicion | Data remanente, recuperacion de datos |

---

## Categoria D: Controles Tecnologicos (A.8)

### A.8.1 Dispositivos de Usuario Final

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.1 | Dispositivos de usuario final | Proteger endpoints | Malware, perdida de dispositivos, acceso no autorizado |

### A.8.2 Derechos de Acceso Especiales

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.2 | Derechos de acceso privilegiados | Restringir y controlar privilegios | Privilege escalation, abuso de admin, Shadow admin |

### A.8.3 Restriccion de Acceso a la Informacion

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.3 | Restriccion de acceso a la informacion | Limitar acceso a necesidad de conocer | Acceso no autorizado, data leakage, IDOR |

### A.8.4 Acceso al Codigo Fuente

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.4 | Acceso al codigo fuente | Proteger codigo fuente | Robo de IP, introduccion de backdoors |

### A.8.5 Autenticacion Segura

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.5 | Autenticacion segura | Asegurar identidad | Weak auth, password attacks, session hijacking |

### A.8.6 Capacidad de Gestion de la Autenticacion

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.6 | Capacidad de gestion de la autenticacion | Gestionar capacidad | DoS por recursos agotados |

### A.8.7 Proteccion contra Malware

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.7 | Proteccion contra malware | Prevenir malware | Infeccion, ransomware, spyware |

### A.8.8 Gestion de Capacidades Tecnicas

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.8 | Gestion de capacidades | Asegurar recursos adecuados | DoS, degradacion de servicio |

### A.8.9 Gestion de Configuraciones

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.9 | Gestion de configuraciones | Asegurar configuracion segura | Misconfiguration, default settings, drift |

### A.8.10 Eliminacion de Activos

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.10 | Eliminacion de activos | Protegar informacion en disposicion | Data remanence, improper disposal |

### A.8.11 Almacenamiento de Datos

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.11 | Almacenamiento de datos | Proteger datos almacenados | Data breach, unencrypted storage |

### A.8.12 Prevencion de Fuga de Datos

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.12 | Prevencion de fuga de datos | Prevenir exfiltracion | DLP bypass, data exfiltration, insider threats |

### A.8.13 Copias de Respaldo de la Informacion

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.13 | Copias de respaldo | Asegurar recuperacion | Ransomware impact, data loss, backup failure |

### A.8.14 Redundancia de los Componentes de Procesamiento de la Informacion

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.14 | Redundancia | Asegurar disponibilidad | Single point of failure, downtime |

### A.8.15 Registro

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.15 | Registro | Habilitar monitoreo | Blind spots, undetected attacks, no forensics |

### A.8.16 Actividades de Monitoreo

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.16 | Monitoreo | Detectar eventos | Delayed detection, missed alerts |

### A.8.17 Sincronizacion de Relojes

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.17 | Sincronizacion de relojes | Habilitar correlacion | Logs no correlacionables, forensics dificil |

### A.8.18 Uso de Utilidades de Sistema

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.18 | Utilidades de sistema | Controlar herramientas | Abuso de tools, living off the land |

### A.8.19 Instalacion de Software en Sistemas Operativos

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.19 | Instalacion de software | Controlar software | Malware, unauthorized software |

### A.8.20 Seguridad en Redes

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.20 | Seguridad en redes | Proteger comunicaciones | Man-in-the-middle, eavesdropping |

### A.8.21 Seguridad de los Servicios de Red

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.21 | Servicios de red | Asegurar servicios | Insecure services, exposed APIs |

### A.8.22 Segregacion de Redes

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.22 | Segregacion de redes | Limitar propagacion | Lateral movement, flat network |

### A.8.23 Filtrado Web

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.23 | Filtrado web | Controlar acceso web | Malware web, phishing, C2 |

### A.8.24 Uso de la Criptografia

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.24 | Uso de criptografia | Proteger confidencialidad | Weak crypto, unencrypted data |

### A.8.25 Desarrollo Seguro de Software

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.25 | Desarrollo seguro | Prevenir vulnerabilidades | OWASP Top 10, insecure coding |

### A.8.26 Requisitos de Seguridad de la Aplicacion

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.26 | Requisitos de seguridad | Especificar seguridad | Requisitos faltantes, seguridad tardia |

### A.8.27 Arquitectura de Seguridad y Principios de Diseno de la Ingenieria de Sistemas

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.27 | Arquitectura de seguridad | Disenar seguridad | Security as afterthought |

### A.8.28 Codificacion Segura

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.28 | Codificacion segura | Implementar seguridad | Buffer overflows, injection, XSS |

### A.8.29 Pruebas de Seguridad en el Desarrollo y Aceptacion

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.29 | Pruebas de seguridad | Validar seguridad | Vulnerabilidades en produccion |

### A.8.30 Desarrollo Subcontratado

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.30 | Desarrollo subcontratado | Controlar terceros | Supply chain risks, backdoors |

### A.8.31 Separacion de los Entornos de Desarrollo, Prueba y Produccion

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.31 | Separacion de entornos | Proteger produccion | Contaminacion, data leakage |

### A.8.32 Control de Cambios

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.32 | Control de cambios | Gestionar cambios | Cambios no autorizados, drift |

### A.8.33 Informacion de Prueba

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.33 | Informacion de prueba | Protegar datos de prueba | Data exposure, PII in test |

### A.8.34 Proteccion de los Sistemas de Suministro de Informacion

| ID | Control | Objetivo | Vulnerabilidades Relacionadas |
|----|---------|----------|------------------------------|
| 8.34 | Sistemas de suministro | Proteger la fuente | Supply chain attacks |

---

## Mapeo CWE a ISO 27001

| CWE | Nombre | Controles ISO 27001 Primarios | Controles Secundarios |
|-----|--------|-------------------------------|----------------------|
| CWE-79 | XSS | 8.26, 8.28 | 8.25, 8.29 |
| CWE-89 | SQL Injection | 8.26, 8.28 | 8.25, 8.15 |
| CWE-78 | OS Command Injection | 8.26, 8.28 | 8.18, 8.19 |
| CWE-22 | Path Traversal | 8.26, 8.28 | 8.9, 8.3 |
| CWE-352 | CSRF | 8.26, 8.5 | 8.24, 8.28 |
| CWE-434 | Unrestricted File Upload | 8.26, 8.28 | 8.7, 8.9 |
| CWE-287 | Improper Authentication | 8.5, 8.6 | 5.6, 5.17 |
| CWE-862 | Missing Authorization | 8.3, 8.2 | 5.18, 5.15 |
| CWE-798 | Hardcoded Credentials | 8.25, 8.28 | 5.6, 8.5 |
| CWE-311 | Missing Encryption | 8.24, 8.11 | 5.31, 8.20 |
| CWE-319 | Cleartext Transmission | 8.20, 8.24 | 8.22, 8.9 |
| CWE-502 | Deserialization | 8.26, 8.28 | 8.7, 8.25 |
| CWE-918 | SSRF | 8.22, 8.26 | 8.20, 8.3 |
| CWE-200 | Information Exposure | 8.9, 8.26 | 8.3, 8.15 |
| CWE-269 | Improper Privilege Management | 8.2, 8.3 | 5.4, 5.18 |

---

## Declaracion de Aplicabilidad (SoA) - Template

| Control | Titulo | Aplicable | Justificacion | Implementacion |
|---------|--------|-----------|---------------|----------------|
| 5.1 | Politicas | [ ] Si [ ] No | | |
| ... | ... | | | |

---

*Catalogo de Controles ISO 27001:2022 S-I-C-A v1.0*
*Basado en ISO/IEC 27001:2022 y ISO/IEC 27002:2022*
