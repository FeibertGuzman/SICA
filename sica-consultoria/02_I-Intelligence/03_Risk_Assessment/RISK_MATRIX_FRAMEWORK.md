# Framework de Matriz de Riesgos
## Fase I: Intelligence - Evaluacion y Cuantificacion de Riesgos

---

## Fundamentos de Riesgo (ISO/IEC 27005)

### Definicion de Riesgo

```
Riesgo = Probabilidad de que una amenaza explote una vulnerabilidad 
         y cause impacto a los activos de informacion

Riesgo = Probabilidad x Impacto
```

### Componentes del Riesgo

| Componente | Descripcion | Ejemplos |
|------------|-------------|----------|
| **Activo** | Recurso con valor para la organizacion | Datos, sistemas, reputacion |
| **Amenaza** | Evento potencial que causa dano | Ransomware, insider, fallo natural |
| **Vulnerabilidad** | Debilidad que puede ser explotada | CVE, configuracion debil, falta de controles |
| **Impacto** | Consecuencia si ocurre | Financiero, reputacional, regulatorio |
| **Probabilidad** | Posibilidad de ocurrencia | Alta/Media/Baja basada en factores |

---

## Metodologia de Evaluacion

### 1. Identificacion de Riesgos

#### Fuentes de Identificacion

| Fuente | Metodo | Frecuencia |
|--------|--------|------------|
| Escaneos de vulnerabilidad | Herramientas automatizadas | Continua |
| Assessment de controles | Auditoria ISO 27001 | Anual |
| Threat Intelligence | Feeds CVE/CISA | Diaria |
| Incidentes pasados | Analisis forense | Post-incidente |
| Auditorias internas | Checklists | Trimestral |
| Feedback operativo | Tickets de soporte | Continua |

#### Taxonomia de Riesgos

| Categoria | Subcategoria | Ejemplo |
|-----------|------------|---------|
| **Tecnologico** | Software | Vulnerabilidad en software legacy |
| | Hardware | Fallo de componente critico |
| | Infraestructura | Interrupcion servicio cloud |
| **Humano** | Interno | Error administrativo |
| | Externo | Phishing dirigido |
| | Terceros | Brecha en proveedor |
| **Fisico** | Instalaciones | Incendio en DC |
| | Medio ambiente | Inundacion |
| **Proceso** | Operacional | Fallo en proceso backup |
| | Legal | Incumplimiento GDPR |

---

### 2. Analisis de Riesgo

#### Analisis Cualitativo

##### Escala de Probabilidad (5 niveles)

| Nivel | Descriptor | Criterios | Frecuencia Esperada |
|-------|------------|-----------|---------------------|
| 5 - Muy Alta | Casi seguro | Exploit publico, facil acceso, sin controles | > 1 vez/mes |
| 4 - Alta | Probable | Explotacion reportada, controles debiles | 1 vez/trimestre |
| 3 - Media | Posible | Vulnerabilidad conocida, controles basicos | 1 vez/ano |
| 2 - Baja | Poco probable | Vulnerabilidad teorica, controles estandar | 1 vez/5 anos |
| 1 - Muy Baja | Remota | Muy dificil de explotar, controles fuertes | < 1 vez/5 anos |

##### Escala de Impacto (5 niveles)

| Nivel | Descriptor | Criterios Financieros | Criterios Operacionales |
|-------|------------|----------------------|------------------------|
| 5 - Catastrofico | Termina el negocio | > $10M o quiebra | Paro total indefinido |
| 4 - Mayor | Impacto severo | $1M - $10M | Paro > 1 semana |
| 3 - Moderado | Impacto significativo | $100K - $1M | Paro > 1 dia |
| 2 - Menor | Impacto limitado | $10K - $100K | Degradacion servicio |
| 1 - Insignificante | Impacto minimo | < $10K | Impacto menor |

#### Analisis Cuantitativo

##### Metodo de Valor Monetario Anualizado (ALE)

```
SLE (Single Loss Expectancy) = Valor del Activo x Exposure Factor
ARO (Annualized Rate of Occurrence) = Frecuencia anual esperada
ALE (Annualized Loss Expectancy) = SLE x ARO

Ejemplo:
- Servidor CRM: Valor = $500,000
- Exposure Factor (impacto breach): 40%
- SLE = $500,000 x 0.40 = $200,000
- ARO (historial): 0.5 (una vez cada 2 anos)
- ALE = $200,000 x 0.5 = $100,000/anual
```

##### Calculo de ROI de Seguridad

```
ROI = (Perdida Evitada - Costo de Control) / Costo de Control

Ejemplo:
- Costo de brecha estimada: $500,000
- Costo de control (WAF): $50,000
- ROI = ($500,000 - $50,000) / $50,000 = 900%
```

---

### 3. Matriz de Riesgo (Heat Map)

#### Matriz 5x5 SICA

```
                     IMPACTO
           Insignif  Menor  Moderado  Mayor  Catastrof
         +---------+--------+--------+--------+---------+
M  Muy   |    A    |   A    |    G   |   R    |    R    |
A  Alta  |    A    |   A    |    G   |   R    |    R    |
Y        +---------+--------+--------+--------+---------+
O  Media |    A    |   A    |    G   |   G    |    R    |
R        +---------+--------+--------+--------+---------+
I  Baja  |    A    |   A    |    A   |   G    |    G    |
A        +---------+--------+--------+--------+---------|
D  Muy   |    A    |   A    |    A   |   A    |    G    |
   Baja  +---------+--------+--------+--------+---------+

Leyenda:
R = RECHACE (Riesgo inaceptable - Accion inmediata)
G = GESTIONE (Riesgo tolerable - Plan de accion)
A = ACEPTABLE (Riesgo bajo - Monitorear)
```

#### Umbrales de Tolerancia

| Zona | Color | Accion Requerida | Aprobacion |
|------|-------|------------------|------------|
| Rojo (R) | Riesgo inaceptable | Tratamiento obligatorio | CEO/CISO |
| Amarillo (G) | Riesgo tolerable | Plan de gestion | CISO |
| Verde (A) | Riesgo aceptable | Monitoreo periodico | Seguridad |

---

### 4. Evaluacion de Riesgo

#### Criterios de Evaluacion

##### Probabilidad Basada en Factores

| Factor | Peso | Score | Justificacion |
|--------|------|-------|---------------|
| Explotabilidad tecnica | 30% | 1-5 | | 
| Exposicion de superficie | 25% | 1-5 | |
| Existencia de exploits | 25% | 1-5 | |
| Controles existentes | 20% | 1-5 | |
| **Puntuacion Ponderada** | 100% | 1-5 | |

##### Impacto Basado en Dimensiones

| Dimension | Peso | Score | Justificacion |
|-----------|------|-------|---------------|
| Financiero | 25% | 1-5 | |
| Operacional | 25% | 1-5 | |
| Reputacional | 20% | 1-5 | |
| Cumplimiento | 15% | 1-5 | |
| Seguridad Fisica/Vida | 15% | 1-5 | |
| **Puntuacion Ponderada** | 100% | 1-5 | |

---

## Registro de Riesgos

### Plantilla de Registro

| ID | Descripcion | Activo | Amenaza | Vuln | Prob | Imp | Score | Nivel | Propietario | Estado |
|----|-------------|--------|---------|------|------|-----|-------|-------|-------------|--------|
| R-001 | | | | | | | | | | |
| R-002 | | | | | | | | | | |

#### Estados del Riesgo

| Estado | Definicion |
|--------|------------|
| **Identificado** | Riesgo reconocido, sin evaluar |
| **En Evaluacion** | Proceso de analisis activo |
| **Aceptado** | Decision de aceptar el riesgo |
| **En Tratamiento** | Plan de accion en ejecucion |
| **Mitigado** | Controles implementados |
| **Transferido** | Seguro/contrato asume riesgo |
| **Evitado** | Actividad eliminada |
| **Residual** | Riesgo despues de controles |

---

## Tratamiento del Riesgo

### Opciones de Tratamiento (4Ts)

| Opcion | Cuando Aplicar | Ejemplo |
|--------|---------------|---------|
| **T**erminate (Evitar) | Riesgo inaceptable, actividad no esencial | Dejar de usar software descontinuado |
| **T**reat (Mitigar) | Reducir probabilidad/impacto | Implementar patching, WAF |
| **T**ransfer (Transferir) | Compartir riesgo con terceros | Seguro cibernetico, outsourcing |
| **T**olerate (Aceptar) | Riesgo bajo, costo tratamiento > beneficio | Aceptar riesgo de info publica |

### Plan de Tratamiento

| ID Riesgo | Tratamiento | Accion Especifica | Responsable | Deadline | Costo Estimado |
|-----------|-------------|-------------------|-------------|----------|----------------|
| | [ ] Evitar [ ] Mitigar [ ] Transferir [ ] Aceptar | | | | |

---

## Monitoreo y Revision

### Indicadores de Riesgo Clave (KRIs)

| KRI | Formula | Umbral Verde | Umbral Amarillo | Umbral Rojo |
|-----|---------|--------------|-----------------|-------------|
| Riesgo promedio por activo | Sum(Riesgos)/Activos | < 2.5 | 2.5 - 3.5 | > 3.5 |
| Riesgos criticos abiertos | Count(Riesgo > 15) | 0 | 1-3 | > 3 |
| Tiempo promedio de cierre | Avg(dias cierre) | < 30 | 30-60 | > 60 |
| Riesgos vencidos | Count(past deadline) | 0 | < 5% | > 5% |

### Ciclo de Revision

| Frecuencia | Actividad | Responsable |
|------------|-----------|-------------|
| Continua | Monitoreo de KRI | SOC |
| Mensual | Revision de riesgos altos | CISO |
| Trimestral | Revision completa del registro | Comite de Riesgo |
| Anual | Assessment formal ISO 27005 | Auditor Externo |

---

## Visualizaciones y Reportes

### Heat Map de Riesgo

```
[Generar visualizacion interactiva:
- Eje X: Impacto (1-5)
- Eje Y: Probabilidad (1-5)
- Burbujas: Riesgos (tamano = valor activo)
- Colores: Rojo/Amarillo/Verde segun zona]
```

### Tendencias de Riesgo

```
[Grafico temporal:
- Riesgo promedio mensual
- Cantidad de riesgos criticos
- Riesgos cerrados vs abiertos
- Comparativa con periodo anterior]
```

### Dashboard Ejecutivo

| Metrica | Valor Actual | Meta | Tendencia |
|---------|---------------|------|-----------|
| Postura de riesgo general | | | |
| Exposicion critica | | 0 | |
| Madurez de gestion de riesgo | | Nivel 4 | |

---

## Apendices

### A. Metodologias de Riesgo Comparadas

| Metodo | Enfoque | Uso Ideal |
|--------|---------|-----------|
| ISO 27005 | Estandar internacional | Cualquier organizacion |
| NIST RMF | Orientado gobierno US | Sector publico/federal |
| OCTAVE | Orientado equipo | Organizaciones pequenas |
| FAIR | Cuantitativo puro | Analisis financiero |
| COSO ERM | Integrado negocio | Enterprise risk |

### B. Glosario

| Termino | Definicion |
|---------|------------|
| Riesgo Inherente | Riesgo sin controles |
| Riesgo Residual | Riesgo despues de controles |
| Apetito de riesgo | Cantidad de riesgo aceptable |
| Tolerancia al riesgo | Umbrales especificos |
| Perfil de riesgo | Distribucion de riesgos de la organizacion |

---

*Framework de Matriz de Riesgos S-I-C-A v1.0*
*Basado en ISO/IEC 27005:2018*
