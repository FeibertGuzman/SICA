# Plantilla de Inventario de Activos de Informacion
## Fase S: Security by Design - Arquitectura Segura

---

## Informacion General del Cliente

| Campo | Valor |
|-------|-------|
| Razon Social | |
| Tipo de Organizacion | [ ] Universidad [ ] Empresa [ ] Startup [ ] Gobierno [ ] Otro |
| Sector | |
| Tamano (empleados) | |
| Ubicacion geografica | |
| Fecha de evaluacion | |
| Responsable SICA | |

---

## Clasificacion de Activos

### Criterios de Valoracion

| Nivel | Descripcion | Criterios |
|-------|-------------|-----------|
| **CRITICO** | Perdida causa impacto catastrofico | Operaciones detenidas, violacion regulatoria masiva, perdida financiera > $1M |
| **ALTO** | Perdida causa impacto significativo | Degradacion servicios, violacion regulatoria, perdida financiera $100K-$1M |
| **MEDIO** | Perdida causa impacto moderado | Interrupcion temporal, reparacion costosa, perdida financiera $10K-$100K |
| **BAJO** | Perdida causa impacto menor | Inconvenientes, reparacion simple, perdida financiera <$10K |

### Matriz de Impacto

| Dimension | CRITICO (5) | ALTO (4) | MEDIO (3) | BAJO (2) |
|-----------|-------------|----------|-----------|----------|
| **Confidencialidad** | Datos regulados expuestos | Datos sensibles corporativos | Datos internos | Datos publicos |
| **Integridad** | Modificacion no detectada | Corrupcion significativa | Errores recuperables | Inconsistencias menores |
| **Disponibilidad** | Paro total > 24h | Degradacion > 4h | Interrupcion < 4h | Impacto minimo |

---

## Categorias de Activos

### 1. ACTIVOS DE HARDWARE

| ID | Descripcion | Ubicacion | Responsable | Criticidad | Valor |
|----|-------------|-----------|-------------|------------|-------|
| HW-001 | | | | [ ] Crit [ ] High [ ] Med [ ] Low | |
| HW-002 | | | | [ ] Crit [ ] High [ ] Med [ ] Low | |
| HW-003 | | | | [ ] Crit [ ] High [ ] Med [ ] Low | |

**Tipos de hardware a considerar:**
- [ ] Servidores fisicos
- [ ] Equipos de red (routers, switches, firewalls)
- [ ] Estaciones de trabajo
- [ ] Dispositivos moviles
- [ ] Equipos de telecomunicaciones
- [ ] Equipos de seguridad fisica
- [ ] Infraestructura de respaldo de energia
- [ ] Equipamiento de refrigeracion

---

### 2. ACTIVOS DE SOFTWARE

| ID | Descripcion | Version | Licencia | Responsable | Criticidad | Dependencias |
|----|-------------|---------|----------|-------------|------------|--------------|
| SW-001 | | | | | [ ] Crit [ ] High [ ] Med [ ] Low | |
| SW-002 | | | | | [ ] Crit [ ] High [ ] Med [ ] Low | |
| SW-003 | | | | | [ ] Crit [ ] High [ ] Med [ ] Low | |

**Categorias de software:**
- [ ] Sistemas Operativos
- [ ] Bases de datos
- [ ] Servidores web/aplicacion
- [ ] Software de seguridad
- [ ] Software de productividad
- [ ] Software especializado/industria
- [ ] Software de respaldo
- [ ] Software de monitoreo

---

### 3. ACTIVOS DE RED

| ID | Componente | Tipo | Segmento | IP/Range | Criticidad | Servicios |
|----|------------|------|----------|----------|------------|-----------|
| NET-001 | | [ ] FW [ ] SW [ ] RT [ ] AP | | | [ ] Crit [ ] High [ ] Med [ ] Low | |
| NET-002 | | [ ] FW [ ] SW [ ] RT [ ] AP | | | [ ] Crit [ ] High [ ] Med [ ] Low | |
| NET-003 | | [ ] FW [ ] SW [ ] RT [ ] AP | | | [ ] Crit [ ] High [ ] Med [ ] Low | |

**Segmentos de red tipicos:**
- DMZ (Demilitarized Zone)
- Red Corporativa
- Red de Servidores
- Red de Administracion
- Red de Invitados
- Red de VoIP
- Red de ICS/SCADA (si aplica)

---

### 4. ACTIVOS DE DATOS/INFORMACION

| ID | Tipo de Dato | Ubicacion | Formato | Volumen | Criticidad | Clasificacion |
|----|--------------|-----------|---------|---------|------------|---------------|
| DATA-001 | | | [ ] DB [ ] File [ ] Cloud | | [ ] Crit [ ] High [ ] Med [ ] Low | [ ] Pub [ ] Int [ ] Conf [ ] Restr |
| DATA-002 | | | [ ] DB [ ] File [ ] Cloud | | [ ] Crit [ ] High [ ] Med [ ] Low | [ ] Pub [ ] Int [ ] Conf [ ] Restr |

**Tipos de datos a mapear:**
- [ ] Informacion personal identificable (PII)
- [ ] Datos financieros
- [ ] Propiedad intelectual / Secretos comerciales
- [ ] Datos de clientes
- [ ] Datos de empleados
- [ ] Informacion de salud (PHI/ePHI)
- [ ] Datos de investigacion
- [ ] Datos operacionales
- [ ] Datos de respaldo

**Clasificacion de datos:**
- **Publico**: Sin restricciones de divulgacion
- **Interno**: Uso corporativo autorizado
- **Confidencial**: Limitado a roles especificos
- **Restringido**: Necesidad de conocer estricta

---

### 5. ACTIVOS DE SERVICIOS

| ID | Servicio | Proveedor | Modelo | Criticidad | SLA | RTO/RPO |
|----|----------|-----------|--------|------------|-----|---------|
| SVC-001 | | | [ ] IaaS [ ] PaaS [ ] SaaS | [ ] Crit [ ] High [ ] Med [ ] Low | | |
| SVC-002 | | | [ ] IaaS [ ] PaaS [ ] SaaS | [ ] Crit [ ] High [ ] Med [ ] Low | | |

**Servicios tipicos:**
- [ ] Cloud Computing (AWS, Azure, GCP)
- [ ] Correo electronico
- [ ] Servicios de respaldo
- [ ] Servicios de DNS
- [ ] Servicios de CDN
- [ ] Servicios de autenticacion
- [ ] Servicios de monitoreo
- [ ] Servicios de comunicacion

---

### 6. ACTIVOS HUMANOS (Roles Clave)

| ID | Rol | Responsabilidad | Conocimiento Critico | Criticidad | BCP |
|----|-----|-----------------|---------------------|------------|-----|
| HR-001 | | | | [ ] Crit [ ] High [ ] Med [ ] Low | [ ] Si [ ] No |
| HR-002 | | | | [ ] Crit [ ] High [ ] Med [ ] Low | [ ] Si [ ] No |

**Roles criticos tipicos:**
- [ ] C-Level (CISO, CTO, CEO)
- [ ] Administradores de sistemas
- [ ] Administradores de red
- [ ] DBA (Database Administrators)
- [ ] Desarrolladores con acceso a produccion
- [ ] Personal de seguridad
- [ ] Personal de soporte critico

---

### 7. ACTIVOS DE REPUTACION/MARCA

| ID | Aspecto | Descripcion | Impacto de Perdida | Criticidad |
|----|---------|-------------|-------------------|------------|
| REP-001 | | | | [ ] Crit [ ] High [ ] Med [ ] Low |
| REP-002 | | | | [ ] Crit [ ] High [ ] Med [ ] Low |

**Activos de reputacion:**
- [ ] Marca corporativa
- [ ] Presencia en redes sociales
- [ ] Relaciones con clientes clave
- [ ] Certificaciones y acreditaciones
- [ ] Relaciones regulatorias

---

## Dependencias Entre Activos

```
DIAGRAMA DE DEPENDENCIAS
========================

[Activo Critico A]
        |
    +---+---+
    |       |
    v       v
[Dep 1]   [Dep 2]
    |         |
    v         v
[Sub-dep] [Sub-dep]

Cascada de fallo: Si [Activo X] falla, afecta a: [Lista]
```

### Tabla de Dependencias

| Activo Principal | Dependencias | Impacto de Cascada | Mitigacion |
|------------------|--------------|-------------------|------------|
| | | | |
| | | | |

---

## Analisis de Riesgo de Activos

| ID Activo | Amenazas Identificadas | Vulnerabilidades | Riesgo Actual | Controles Existentes | Riesgo Residual |
|-----------|----------------------|------------------|---------------|---------------------|-----------------|
| | | | [ ] Crit [ ] High [ ] Med [ ] Low | | [ ] Crit [ ] High [ ] Med [ ] Low |
| | | | [ ] Crit [ ] High [ ] Med [ ] Low | | [ ] Crit [ ] High [ ] Med [ ] Low |

---

## Inventario de Proveedores Criticos

| Proveedor | Servicio | Acceso a Datos | Criticidad | Evaluacion de Riesgo | Contrato SLA |
|-----------|----------|----------------|------------|---------------------|--------------|
| | | [ ] Si [ ] No | | | |
| | | [ ] Si [ ] No | | | |

---

## Plan de Proteccion del Activo

### Controles de Seguridad Aplicables

| ID Activo | Control ISO 27001 | Descripcion | Implementado | Prioridad |
|-----------|-------------------|-------------|--------------|-----------|
| | | | [ ] Si [ ] No [ ] Parcial | |
| | | | [ ] Si [ ] No [ ] Parcial | |

### Resumen de Inventario

| Categoria | Total Activos | Criticos | Altos | Medios | Bajos |
|-----------|--------------|----------|-------|--------|-------|
| Hardware | | | | | |
| Software | | | | | |
| Red | | | | | |
| Datos | | | | | |
| Servicios | | | | | |
| Humanos | | | | | |
| **TOTAL** | | | | | |

---

## Firmas de Aprobacion

| Rol | Nombre | Firma | Fecha |
|-----|--------|-------|-------|
| Responsable de Seguridad | | | |
| Responsable de TI | | | |
| Propietario de Negocio | | | |
| Consultor SICA | | | |

---

## Anexos

1. Diagramas de red
2. Diagramas de arquitectura de sistemas
3. Listado de aplicaciones detallado
4. Inventario de certificados digitales
5. Inventario de cuentas privilegiadas

---

*Plantilla S-I-C-A v1.0 - Actualizar cada 6 meses o ante cambios significativos*
