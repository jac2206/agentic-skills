# Software Testing Usage

**Idioma / Language:** [Español](#español) | [English](#english)

Operational instructions: [Software Testing](../SKILL.md).

## Español

### Descripción

Diagnostica y organiza pruebas de software con trazabilidad y evidencia, respetando los permisos disponibles.

### Contexto

Ejecuta el prompt en el proyecto que deseas evaluar. Sustituye `<project-path>` por su ruta; no autoriza escrituras ni instalación.

### Prompt de ejemplo

```text
Usa software-testing en modo Guided para diagnosticar <project-path> en solo lectura y recomendar opciones de pruebas según los riesgos y herramientas existentes. No ejecutes pruebas de carga ni modifiques archivos.
```

### Resultado esperado

Diagnóstico con evidencia, limitaciones y opciones contextualizadas para elegir capacidades; ninguna ejecución o cobertura se da por supuesta.

### Criterios de revisión

- Herramientas y brechas citan evidencia; las opciones no autorizan cambios.
- Los resultados desconocidos se identifican y se pide una selección antes del trabajo dependiente.

### Estado de ejecución

Escenario ilustrativo; no ejecutado como parte de la creación de esta Skill.

### Casos de prueba en Markdown

En el proyecto de destino, con requisitos y criterios disponibles, ejecuta:

```text
Usa software-testing en modo Direct para crear casos de prueba a partir de los criterios de aceptación existentes en <project-path>. Guarda los casos en Markdown en la ubicación de documentación de QA del proyecto. No ejecutes pruebas ni instales dependencias.
```

Sustituye `<project-path>` por la ruta del proyecto. Para un catálogo nuevo de varios casos, espera un índice y un archivo por caso en carpetas de módulo o dominio, respetando las convenciones existentes; si no las hay, la ruta predeterminada es `docs/qa/test-case/`. Revisa los enlaces, identificadores, datos, pasos y resultados esperados, así como las tildes y caracteres; no debe presentar ejecuciones supuestas. Solicita HTML expresamente si necesitas esa vista. Escenario ilustrativo; no ejecutado.

## English

### About this Skill

Diagnoses and organizes software testing with traceability and evidence, respecting available permissions.

### Context

Run the prompt in the project to assess. Replace `<project-path>` with its path; this does not authorize writes or installation.

### Example prompt

```text
Use software-testing in Guided mode to diagnose <project-path> read-only and recommend testing options based on existing risks and tools. Do not execute load tests or modify files.
```

### Expected result

A diagnosis with evidence, limitations and contextual capability choices; no execution or coverage is assumed.

### Review criteria

- Tools and gaps cite evidence; options do not authorize changes.
- Unknown results are identified and a selection is requested before dependent work.

### Execution status

Illustrative scenario; not executed as part of creating this Skill.

### Test cases in Markdown

In the target project, with requirements and criteria available, run:

```text
Use software-testing in Direct mode to create test cases from the existing acceptance criteria in <project-path>. Save the cases in Markdown in the project's QA documentation location. Do not run tests or install dependencies.
```

Replace `<project-path>` with the project path. For a new multi-case catalog, expect an index and one file per case in module or domain folders, respecting existing conventions; if none exist, the default location is `docs/qa/test-case/`. Check links, identifiers, data, steps and expected results, as well as accented and other characters; do not present assumed executions. Explicitly request HTML if that view is needed. Illustrative scenario; not executed.
