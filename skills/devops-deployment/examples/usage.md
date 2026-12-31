# DevOps Deployment Usage

**Idioma / Language:** [Español](#español) | [English](#english)

Operational instructions: [SKILL.md](../SKILL.md).

## Español

### Descripción

Analiza y mejora la entrega, infraestructura y preparación operativa de una
aplicación. No ejecuta acciones remotas ni genera costos sin autorización explícita.

### Contexto

Abra el proyecto objetivo en su entorno de agente y haga accesible esta Skill.
Sustituya `<ruta-del-proyecto>` por la ruta real y `<presupuesto>` por el límite
mensual y su moneda, o indique que es desconocido. El prompt autoriza únicamente
análisis y recomendaciones locales; no requiere credenciales.

### Prompt de ejemplo

```text
Usa devops-deployment en modo guiado en <ruta-del-proyecto>. Analiza la entrega
existente y, si no hay estrategia definida, compara alternativas aplicables para
un presupuesto de <presupuesto>. Recomienda una opción y documenta supuestos,
costos estimados o desconocidos, riesgos, rollback y verificaciones pendientes.
No modifiques archivos ni ejecutes despliegues, operaciones remotas o con costo.
```

### Resultado esperado

Diagnóstico y comparación sustentados, recomendación y pasos pendientes, con
evidencia y límites explícitos; sin cambios ni operaciones remotas.

### Criterios de revisión

- La propuesta respeta la infraestructura existente y declara supuestos y costos.
- Las verificaciones reales se distinguen de las pendientes y de la recomendación.

### Estado de ejecución

Escenario ilustrativo; no ejecutado como parte de la creación de esta Skill.

## English

### About this Skill

Analyzes and improves an application's delivery, infrastructure and operational
readiness. It does not perform remote actions or incur costs without explicit authority.

### Context

Open the target project in your agent environment and make this Skill accessible.
Replace `<ruta-del-proyecto>` with the actual path and `<presupuesto>` with the
monthly limit and currency, or state that it is unknown. The prompt authorizes
local analysis and recommendations only; no credentials are needed.

### Example prompt

```text
Use devops-deployment in guided mode in <ruta-del-proyecto>. Analyze existing
delivery and, if no strategy is defined, compare applicable alternatives for a
budget of <presupuesto>. Recommend one and document assumptions, estimated or
unknown costs, risks, rollback and outstanding verification. Do not modify files
or perform deployments, remote operations or operations that incur costs.
```

### Expected result

Evidence-backed diagnosis and comparison, recommendation and next steps with
explicit evidence and limits; no changes or remote operations.

### Review criteria

- The proposal respects existing infrastructure and states assumptions and costs.
- Actual checks are distinguished from pending checks and the recommendation.

### Execution status

Illustrative scenario; not executed as part of this Skill's creation.
