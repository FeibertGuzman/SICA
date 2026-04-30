# Plantilla de Threat Modeling - Metodologia STRIDE
## Fase S: Security by Design - Modelado de Amenazas

---

## Informacion del Proyecto

| Campo | Valor |
|-------|-------|
| Sistema/Aplicacion analizada | |
| Version | |
| Alcance del analisis | |
| Responsable del sistema | |
| Analista SICA | |
| Fecha | |
| Revision | |

---

## Diagrama de Flujo de Datos (DFD)

### Nivel 0: Contexto

```
+------------------+
|                  |
|   [Entidad       |     +------------------+
|    Externa]      |---->|                  |
|                  |     |   Sistema en     |
|   (Usuario/      |<----|   Analisis       |
|    Sistema)      |     |                  |
+------------------+     +------------------+
         |
         | Flujo de Datos
         v
+------------------+
|                  |
|  [Almacenamiento |
|   de Datos]      |
|                  |
+------------------+
```

### Nivel 1: Descomposicion

```
+------------------+      +------------------+      +------------------+
|                  |      |                  |      |                  |
|   [Proceso 1]    |----->|   [Proceso 2]    |----->|   [Proceso 3]    |
|   Autenticacion  |      |   Logica de      |      |   Respuesta      |
|                  |      |   Negocio        |      |                  |
+------------------+      +------------------+      +------------------+
         |                         |                         |
         v                         v                         v
+------------------+      +------------------+      +------------------+
|                  |      |                  |      |                  |
|   [Data Store]   |      |   [Data Store]   |      |   [External      |
|   Credenciales   |      |   Datos App      |      |    Service]      |
+------------------+      +------------------+      +------------------+
```

---

## Elementos del DFD

### Procesos (Circulos/Burbujas)

| ID | Nombre | Descripcion | Nivel de Confianza |
|----|--------|-------------|-------------------|
| P1 | | | [ ] Alta [ ] Media [ ] Baja |
| P2 | | | [ ] Alta [ ] Media [ ] Baja |
| P3 | | | [ ] Alta [ ] Media [ ] Baja |

### Almacenes de Datos (Rectangulos con borde izquierdo abierto)

| ID | Nombre | Tipo de Datos | Sensibilidad |
|----|--------|---------------|--------------|
| D1 | | | [ ] Critica [ ] Alta [ ] Media [ ] Baja |
| D2 | | | [ ] Critica [ ] Alta [ ] Media [ ] Baja |

### Flujos de Datos (Flechas)

| ID | Origen | Destino | Datos Transmitidos | Protocolo/Encriptacion |
|----|--------|---------|-------------------|----------------------|
| F1 | | | | |
| F2 | | | | |

### Entidades Externas (Rectangulos)

| ID | Nombre | Tipo | Nivel de Confianza |
|----|--------|------|-------------------|
| E1 | | [ ] Usuario [ ] Sistema [ ] API | [ ] Alta [ ] Media [ ] Baja |
| E2 | | [ ] Usuario [ ] Sistema [ ] API | [ ] Alta [ ] Media [ ] Baja |

---

## Analisis STRIDE

### S - Spoofing (Suplantacion)

| ID | Elemento | Escenario de Amenaza | Mitigacion | Prioridad |
|----|----------|---------------------|------------|-----------|
| S1 | | | | [ ] Alta [ ] Media [ ] Baja |
| S2 | | | | [ ] Alta [ ] Media [ ] Baja |

**Preguntas guia:**
- Puede alguien suplantar la identidad de un usuario legitimo?
- Se validan adecuadamente las credenciales?
- Existen tokens de sesion predecibles?

**Controles tipicos:**
- Autenticacion multifactor (MFA)
- Tokens de sesion criptograficamente seguros
- Validacion de certificados
- Biometria

---

### T - Tampering (Manipulacion)

| ID | Elemento | Escenario de Amenaza | Mitigacion | Prioridad |
|----|----------|---------------------|------------|-----------|
| T1 | | | | [ ] Alta [ ] Media [ ] Baja |
| T2 | | | | [ ] Alta [ ] Media [ ] Baja |

**Preguntas guia:**
- Puede alguien modificar datos en transito?
- Los datos en reposo estan protegidos contra modificacion?
- Existen controles de integridad?

**Controles tipicos:**
- TLS/SSL para datos en transito
- Firmas digitales
- Hashes criptograficos
- Controles de integridad de archivos

---

### R - Repudiation (Repudio)

| ID | Elemento | Escenario de Amenaza | Mitigacion | Prioridad |
|----|----------|---------------------|------------|-----------|
| R1 | | | | [ ] Alta [ ] Media [ ] Baja |
| R2 | | | | [ ] Alta [ ] Media [ ] Baja |

**Preguntas guia:**
- Se registran todas las acciones criticas?
- Los logs son inmutables?
- Se correlacionan eventos de seguridad?

**Controles tipicos:**
- Logging exhaustivo de eventos de seguridad
- Firmas de logs
- SIEM para correlacion
- Logs de acceso a bases de datos

---

### I - Information Disclosure (Divulgacion de Informacion)

| ID | Elemento | Escenario de Amenaza | Mitigacion | Prioridad |
|----|----------|---------------------|------------|-----------|
| I1 | | | | [ ] Alta [ ] Media [ ] Baja |
| I2 | | | | [ ] Alta [ ] Media [ ] Baja |

**Preguntas guia:**
- Se expone informacion sensible en errores?
- Los datos estan cifrados adecuadamente?
- Existen problemas de autorizacion?

**Controles tipicos:**
- Cifrado en reposo y en transito
- Manejo seguro de errores
- Principio de menor privilegio
- Data Loss Prevention (DLP)

---

### D - Denial of Service (Negacion de Servicio)

| ID | Elemento | Escenario de Amenaza | Mitigacion | Prioridad |
|----|----------|---------------------|------------|-----------|
| D1 | | | | [ ] Alta [ ] Media [ ] Baja |
| D2 | | | | [ ] Alta [ ] Media [ ] Baja |

**Preguntas guia:**
- Se pueden saturar recursos facilmente?
- Existen limites de rate?
- Hay redundancia en componentes criticos?

**Controles tipicos:**
- Rate limiting
- WAF (Web Application Firewall)
- CDN con proteccion DDoS
- Auto-scaling
- Circuit breakers

---

### E - Elevation of Privilege (Elevacion de Privilegios)

| ID | Elemento | Escenario de Amenaza | Mitigacion | Prioridad |
|----|----------|---------------------|------------|-----------|
| E1 | | | | [ ] Alta [ ] Media [ ] Baja |
| E2 | | | | [ ] Alta [ ] Media [ ] Baja |

**Preguntas guia:**
- Existen vulnerabilidades de inyeccion?
- Se validan todas las entradas?
- Los usuarios pueden escalar privilegios horizontal/verticalmente?

**Controles tipicos:**
- Validacion de entrada estricta
- Parameterized queries
- Control de acceso basado en roles (RBAC)
- Principio de menor privilegio
- Sandboxing

---

## Matriz de Amenazas STRIDE

| Amenaza | S | T | R | I | D | E | Total |
|---------|---|---|---|---|---|---|-------|
| Elemento 1 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | |
| Elemento 2 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | |
| Elemento 3 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | |

**Leyenda:**
- [ ] = Aplica a este elemento
- Numero de amenazas identificadas por categoria

---

## Priorizacion de Amenazas (DREAD)

Para cada amenaza identificada, calcular score DREAD (1-10):

| Amenaza ID | D | R | E | A | Dd | Total/5 | Prioridad |
|------------|---|---|---|---|----|---------|-----------|
| | | | | | | | [ ] Crit [ ] High [ ] Med [ ] Low |
| | | | | | | | [ ] Crit [ ] High [ ] Med [ ] Low |

**Metricas DREAD:**
- **D**amage (Dano): Impacto potencial (1=bajo, 10=catastrofico)
- **R**eproducibility (Reproducibilidad): Facilidad de repeticion (1=dificil, 10=sencillo)
- **E**xploitability (Explotabilidad): Esfuerzo para explotar (1=experto, 10=script kiddie)
- **A**ffected Users (Usuarios Afectados): Cantidad de usuarios impactados (1=pocos, 10=todos)
- **D**iscoverability (Descubribilidad): Facilidad de descubrimiento (1=dificil, 10=obvio)

---

## Resumen de Amenazas y Controles

| ID Amenaza | Categoria | Elemento | Descripcion | Riesgo | Control | Estado |
|------------|-----------|----------|-------------|--------|---------|--------|
| | | | | | | [ ] Impl [ ] Parcial [ ] Pendiente |
| | | | | | | [ ] Impl [ ] Parcial [ ] Pendiente |

---

## Plan de Mitigacion

### Fase 1: Amenazas Criticas (Score DREAD >= 8)

| ID | Amenaza | Accion | Responsable | Fecha Limite |
|----|---------|--------|-------------|--------------|
| | | | | |

### Fase 2: Amenazas Altas (Score DREAD 6-7)

| ID | Amenaza | Accion | Responsable | Fecha Limite |
|----|---------|--------|-------------|--------------|
| | | | | |

### Fase 3: Amenazas Medias/Bajas (Score DREAD < 6)

| ID | Amenaza | Accion | Responsable | Fecha Limite |
|----|---------|--------|-------------|--------------|
| | | | | |

---

## Validacion del Modelo

| Pregunta | Respuesta | Comentarios |
|----------|-----------|-------------|
| Se identificaron todos los puntos de entrada? | [ ] Si [ ] No | |
| Se consideraron todas las arquitecturas de confianza? | [ ] Si [ ] No | |
| Se documentaron supuestos de seguridad? | [ ] Si [ ] No | |
| Se valido con el equipo de desarrollo? | [ ] Si [ ] No | |
| Se valido con arquitectos de seguridad? | [ ] Si [ ] No | |

---

## Lecciones Aprendidas

1.
2.
3.

---

## Proximas Acciones

1.
2.
3.

---

## Firmas

| Rol | Nombre | Firma | Fecha |
|-----|--------|-------|-------|
| Arquitecto de Seguridad | | | |
| Lider de Desarrollo | | | |
| Analista SICA | | | |

---

## Anexos

1. Diagramas de arquitectura detallados
2. Documentacion de APIs
3. Inventario de componentes de terceros
4. Politicas de seguridad aplicables

---

*Plantilla STRIDE S-I-C-A v1.0*
