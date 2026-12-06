# Database Design Usage

**Idioma / Language:** [Español](#español) | [English](#english)

Operational instructions: [database-design](../SKILL.md).

## Español

### Descripción

`database-design` diseña, evoluciona, revisa y documenta modelos de datos según la evidencia y el alcance autorizado.

### Contexto

Ejecuta los prompts en el proyecto objetivo con la Skill y sus referencias disponibles. Sustituye `<workspace>` por la ruta del proyecto, `<requirements>` por los requisitos y `<scope>` por el alcance real. Los ejemplos de cambios autorizan archivos locales dentro del alcance indicado; no autorizan ejecución sobre bases de datos, instalaciones ni producción.

### Prompts de ejemplo

**Diseño desde cero**
```text
Usa database-design en <workspace> para diseñar una base de datos a partir de <requirements>. Compara motores, recomienda uno y entrega el modelo y sus supuestos en español.
```

**Evolución con Prisma**
```text
Usa database-design en <workspace> para implementar en los archivos locales de Prisma el cambio <scope>, respetando las convenciones y migraciones existentes. No ejecutes cambios en la base de datos.
```

**Migración**
```text
Usa database-design en <workspace> para generar una migración versionada y SQL completo para <scope>. Analiza datos, compatibilidad, bloqueos, backfill y recuperación; no ejecutes la migración.
```

**Documentación**
```text
Usa database-design en <workspace> para documentar en Markdown la base de datos existente dentro de <scope>, con diccionario y diagrama Mermaid. Identifica evidencia, incertidumbres y diferencias no verificadas.
```

**Diagnóstico**
```text
Usa database-design para revisar en solo lectura los modelos y migraciones de <workspace> dentro de <scope>. Entrega hallazgos respaldados, riesgos y recomendaciones sin conectarte ni modificar la base de datos.
```

**Diagnóstico DBA con evidencia disponible**
```text
Usa database-design en <workspace> para analizar la evidencia disponible en <scope> sobre rendimiento, bloqueos, conexiones, backups y replicación. Distingue hipótesis de hechos y propone verificaciones; no te conectes ni ejecutes cambios en la base de datos.
```

### Resultado esperado

Un diseño, cambio local, migración, documentación o diagnóstico acorde con el prompt, con supuestos y evidencia identificados y sin efectos no autorizados.
La documentación persistente usa la ubicación existente del proyecto o, en su ausencia, `docs/data/`; solo se crean los archivos necesarios.
Para un diseño nuevo completo, se espera un diccionario por campo y, para SQL, un diagrama entidad-relación Mermaid con tablas, campos y claves, salvo que se solicite un alcance menor.

### Criterios de revisión

- El resultado respeta la tecnología y convenciones existentes, o justifica las decisiones para un sistema nuevo.
- Las propuestas, las comprobaciones realizadas y el estado real observado están diferenciados; se indican riesgos y límites.
- Los tipos, restricciones, consultas y riesgos de evolución relevantes se justifican con evidencia o se señalan como desconocidos.
- Las recomendaciones DBA distinguen evidencia disponible, hipótesis y recuperación o disponibilidad no verificadas.
- Los cambios de archivos se limitan al alcance; ninguna migración se ejecuta por estos ejemplos.

### Estado de ejecución

Escenarios ilustrativos; no ejecutados como parte de la creación de la Skill.

## English

### About this Skill

`database-design` designs, evolves, reviews and documents data models based on evidence and authorized scope.

### Context

Run the prompts in the target project with the Skill and its references available. Replace `<workspace>` with the project path, `<requirements>` with requirements and `<scope>` with the actual scope. The change examples authorize local files within that scope; they do not authorize database execution, installation or production changes.

### Example prompts

**Design from scratch**
```text
Use database-design in <workspace> to design a database from <requirements>. Compare engines, recommend one and deliver the model and assumptions in English.
```

**Prisma evolution**
```text
Use database-design in <workspace> to implement the change <scope> in local Prisma files, respecting existing conventions and migrations. Do not execute database changes.
```

**Migration**
```text
Use database-design in <workspace> to generate a versioned migration and complete SQL for <scope>. Analyze data, compatibility, locks, backfill and recovery; do not execute the migration.
```

**Documentation**
```text
Use database-design in <workspace> to document the existing database within <scope> in Markdown, with a dictionary and Mermaid diagram. Identify evidence, uncertainties and unverified differences.
```

**Diagnosis**
```text
Use database-design to review models and migrations in <workspace> within <scope> read-only. Deliver supported findings, risks and recommendations without connecting to or changing the database.
```

**DBA diagnosis with available evidence**
```text
Use database-design in <workspace> to analyze available evidence in <scope> about performance, locks, connections, backups and replication. Distinguish hypotheses from facts and propose checks; do not connect to or execute changes on the database.
```

### Expected result

A design, local change, migration, documentation or diagnosis matching the prompt, with identified assumptions and evidence and no unauthorized effects.
Persistent documentation uses the project's existing location or, if none exists, `docs/data/`; only necessary files are created.
For a complete new design, expect a field-level dictionary and, for SQL, a Mermaid entity-relationship diagram with tables, fields and keys unless a narrower scope is requested.

### Review criteria

- The result respects existing technology and conventions, or justifies decisions for a new system.
- Proposals, performed checks and observed actual state are distinguished; risks and limits are stated.
- Relevant types, constraints, queries and evolution risks are justified with evidence or identified as unknown.
- DBA recommendations distinguish available evidence, hypotheses and unverified recovery or availability.
- File changes stay within scope; none of these examples executes a migration.

### Execution status

Illustrative scenarios; not executed as part of creating this Skill.
