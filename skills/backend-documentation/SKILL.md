---
name: backend-documentation
description: >
  Analyzes an existing backend and creates or maintains evidence-based technical
  documentation for the system overview and its implemented use cases. Use when
  documentation must reflect the actual code of APIs, application flows, domain
  logic, persistence, integrations, infrastructure, and execution flows without
  inventing behavior.
metadata:
  version: "2.0.0"
---

# Backend Documentation

## Text artifact encoding

When writing text artifacts, preserve their intended characters with a Unicode-safe write path. If a shell or process pipeline transports non-ASCII text, verify that the same path round-trips representative characters before writing. Read saved artifacts back and inspect for unexpected literal question marks, replacement characters or mojibake; valid UTF-8 alone does not prove text was preserved. Correct corruption or report the affected output as incomplete. Respect legitimate question marks and the caller's language. This check does not authorize file writes.

Analyze a backend implementation and create or update technical documentation that
describes the behavior supported by the code.

The general overview output is `docs/main.md` by design. Use-case documents are
created under the documentation location discovered in the analyzed project.

`docs/main.md` is the deliberate path contract for the general overview. For
use-case documents and supporting material, adapt to the project's actual paths,
documentation conventions, templates, and terminology rather than imposing a
fixed project structure.

For every documented use case, reconstruct and document its actual execution
flow. By default, include a Mermaid flow diagram supported by implementation
evidence. Honor an explicit user request to omit it or use another format; absent
such a request, follow a project-local template that omits diagrams. Do not ask
the user to choose a template or diagram format when these defaults suffice.

## Purpose

This Skill reconstructs a backend's implemented behavior from its source code,
configuration, tests, and existing documentation.

It can analyze Clean Architecture, Onion, Hexagonal, DDD, MVC, layered, or other
backend structures, but it does not depend on any particular language, framework,
ORM, database, cloud provider, messaging system, directory layout, or naming
convention.

The documentation is a traceable description of the implementation, not a design
proposal, requirements document, or idealized architecture.

## When to use

Use this Skill when the user asks to:

- Document an existing backend from its implementation.
- Generate or maintain `docs/main.md`.
- Generate or maintain use-case documentation under the project's established
  documentation location, such as `docs/use-case/`.
- Audit existing backend documentation against the code.
- Explain API flows across routes, controllers, application services, domain,
  persistence, events, or external integrations.
- Generate or update Mermaid flow diagrams for implemented use cases.
- Update technical documentation after backend changes.
- Reconstruct how a backend use case actually executes from its entry point to
  its final response or side effect.

## When not to use

Do not use this Skill when:

- The backend does not exist or there is no implementation to inspect.
- The user wants a future-state architecture, product requirements, or API design
  that is not backed by an existing implementation.
- The task is only to write a generic tutorial or conceptual architecture guide.
- The task is only to generate API reference from a formal specification when no
  code analysis or maintenance is required.
- The requested output is unrelated to backend technical documentation.

## Core Principles

### 1. Evidence before prose

Every documented behavior must be supported by identifiable evidence in source
code, configuration, tests, generated schemas, or existing documentation that is
still consistent with the implementation.

Prefer direct implementation evidence over names, comments, conventions, or
assumptions.

### 2. Document behavior, not architectural intent

Describe what the application actually does, including inconsistencies,
unimplemented paths, implicit behavior, and missing evidence when relevant.

Do not upgrade names such as `domain`, `service`, or `repository` into claims about
a specific architecture unless their relationships support that claim.

### 3. Preserve useful documentation

Before changing an existing document, compare it with the current implementation.

Keep valid content, update changed sections, and remove or qualify claims that no
longer match the code.

Do not regenerate unrelated documents.

### 4. Calibrated certainty

Separate confirmed behavior from inferred structure and unknowns.

If the code does not provide enough evidence, state that it could not be determined
and identify the missing evidence rather than filling the gap with a plausible
assumption.

### 5. Diagrams must represent implementation

A diagram is documentation of the implementation, not a conceptual architecture
diagram.

Every node, connection, decision, persistence operation, integration, event, and
response represented in a use-case flow diagram must be supported by evidence.

Do not create diagrams merely because they look useful. Create them because they
accurately communicate the actual execution flow.

## Inputs

### Required

- Backend repository or source tree.
  - Inspect the actual implementation, not only its README or file names.

- Existing documentation, when present.
  - Discover its root, index files, use-case locations, naming conventions,
    templates, and structure before changing any documentation.
  - Do not assume a fixed use-case path or template filename.

### Optional

- A requested scope, domain, module, endpoint, or set of use cases.
  - If supplied, prioritize it while preserving dependencies needed to explain
    the flow.

- Runtime configuration examples, API specifications, migration history, or test
  commands.
  - Use them only as corroborating evidence and distinguish them from source-code
    behavior.

- A base revision or change set for incremental documentation updates.
  - Compare the relevant implementation and documentation changes when available.

## Outputs

The Skill should produce:

### General documentation

- `docs/main.md`
  - Create it when it does not exist.
  - When another overview document exists, inspect it as supporting project
    documentation.
  - Keep the requested general output at `docs/main.md`.
  - Include a concise, evidence-based overview of purpose, functional context,
    architecture, modules, technologies, relevant components, security,
    persistence, events, external integrations, infrastructure, project
    organization, and a use-case index when those facts are supported.

### Use-case documentation

- Use-case documentation in the project's established documentation location.
  - One document per implemented use case, organized according to the discovered
    project convention.
  - Discover and read any local template or representative existing documents
    before writing.
  - The local template belongs to the analyzed project; never copy it into this
    Skill.
  - Honor an explicitly selected template. Otherwise use a project-local template
    when present; for a new use-case document without one, use the bundled
    [use-case template](templates/use-case-document.md), adapted to the evidence
    and existing project conventions. Preserve existing documents during updates.

### Flow diagrams

- By default, a Mermaid flow diagram for each documented use case. An explicit
  user request may omit the diagram or select another format. In the absence of
  such a request, follow a project-local template that omits diagrams and respect
  any project diagram format convention.
  - The diagram must be generated from the actual implementation.
  - It must represent the execution path of the use case.
  - It must follow applicable visual and structural conventions in the selected
    template and the project.
  - It must be updated whenever the implementation flow changes.

### Change summary

- A change summary.
  - Identify created, updated, retained, removed, and unresolved documentation
    items.
  - Identify the evidence or implementation area that motivated each change.

## Workflow

Execute the following process:

### 1. Establish scope and repository conventions

- Read applicable repository instructions.
- Inspect the project tree, package/build metadata, entry points, and existing
  documentation structure.
- Locate the project's general overview, documentation roots, existing use-case
  files, local templates or representative documents, and naming conventions.
- Treat `docs/main.md` as the general overview output contract, not evidence that
  the file already exists. Discover use-case locations and template filenames
  from the project rather than assuming paths such as `docs/use-case/template.md`.
- If a local use-case template exists, read it completely enough to understand
  its required structure, expected detail, diagram conventions, and examples.

### 2. Build an implementation inventory

Locate, when present:

- routes
- controllers
- handlers
- middleware
- DTOs
- schemas
- validators
- application services
- use cases
- entities
- value objects
- domain services
- interfaces
- repositories
- infrastructure
- database adapters
- ORM models
- migrations
- events
- queues
- external clients
- configuration
- authentication
- authorization
- error handling
- tests

Use imports, calls, registrations, dependency injection, schemas, and tests to
establish relationships.

Do not infer relationships from directory names alone.

### 3. Trace implemented use cases

Start from confirmed entry points such as:

- HTTP routes
- message consumers
- scheduled jobs
- event handlers
- CLI commands
- background workers
- other confirmed application entry points

For each use case:

- Follow the execution path through middleware, validation,
  controller/handler, application service, domain logic, repositories,
  persistence, events, and external integrations.
- Record inputs, transformations, branching rules, side effects, return values,
  errors, and dependencies.
- Identify the actual success and failure paths.
- Identify important validations and conditional branches.
- Identify database reads and writes.
- Identify external service calls.
- Identify published or consumed events.
- Identify authentication and authorization checks when applicable.
- Include non-HTTP entry points when they represent real application use cases.
- Use tests to confirm behavior, edge cases, status codes, and error contracts.
- Do not treat an unexecuted or stale test as proof without checking the code.

Create an internal evidence map before writing the documentation.

### 4. Reconcile existing documentation

Compare each documented claim with the evidence map and current code.

For a documented API contract, compare the relevant specification, the actual
route registration including composed prefixes, handlers and schemas, tests,
and the use-case document. Record the paths and any differing method, route,
input, output or security contract. Code supports a claim about current behavior;
an approved specification may describe a different intended contract. Identify
which source is current or superseded only when evidence establishes it. Report
conflicts and hand specification or implementation changes to their owners;
do not silently rewrite an approved specification or change product behavior.

Classify claims as:

- confirmed
- contradicted
- stale
- inferred
- unresolved

Then:

- Preserve confirmed material.
- Revise stale material.
- Remove contradictions.
- Qualify inferred information.
- Mark unresolved facts explicitly.

### 5. Update the general documentation

Create or minimally edit `docs/main.md` according to the existing project style.

- Do not assume it exists before inspection.
- Include only applicable sections supported by evidence.
- Link to actual use-case documents.
- Keep the use-case index synchronized with the cases documented under the
  discovered use-case location.
- Describe architecture as observed relationships.
- Label architectural interpretations when they are not explicit in the
  implementation.

### 6. Update use-case documentation

Create or minimally edit one document per confirmed use case under the discovered
directory and naming convention.

If an explicitly selected or project-local template exists:

- Read it before generating the document.
- Follow its structure, subject to explicit user overrides.
- Follow its sections, formatting, examples, Mermaid conventions, and expected
  level of detail.
- Do not replace or redesign the template.

If no template exists and a new document is needed:

- Use the bundled `templates/use-case-document.md` as a starting point.
- Adapt it to representative existing documents and the project's style.
- Remove illustrative content and unsupported sections; include only confirmed
  behavior or clearly labeled unknowns.

When updating an existing document, retain its useful established structure and
make targeted changes rather than replacing it with the bundled template.

Use only applicable sections.

Depending on the implementation, a use-case document may include:

- endpoint and method
- actors and security
- preconditions
- prerequisites
- input parameters
- headers
- path parameters
- query parameters
- request body
- DTOs
- field details
- validation
- main flow
- application service
- domain objects and rules
- repositories and persistence
- events
- external integrations
- successful responses
- errors
- exceptions
- dependencies
- implementation details
- technical considerations
- field mapping
- examples
- Mermaid flow diagram

Mark a field as unknown or not evidenced when the implementation does not
establish it.

Do not create illustrative examples that look like real contracts unless they are
derived from schemas, tests, or actual code.

### 7. Generate the flow diagram

Generate or update a Mermaid flow diagram by default. Honor an explicit user
request to omit the diagram or use another format. Otherwise follow a local
template that omits diagrams, and use the project's diagram format convention
when one exists. Keep simple flows concise and disclose unsupported portions.

The diagram must be derived from the evidence map created during implementation
analysis. Apply the remaining diagram steps only when a diagram is included.

#### Diagram construction

Trace the real execution flow from the entry point to the final outcome.

Represent, when applicable:

- route or entry point
- middleware
- authentication
- authorization
- validation
- controller or handler
- application service or use case
- domain services
- entities or important domain operations
- repositories
- database operations
- transactions
- external services
- queues
- event buses
- event publication
- response mapping
- success response
- error response
- relevant exception or rejection paths

#### Decision branches

Represent meaningful conditional behavior, such as:

- validation failures
- authorization failures
- entity not found
- duplicate records
- business rule rejection
- external service failures
- database failures
- conditional persistence
- conditional event publication
- fallback behavior

Do not add branches merely because they are common patterns.

A branch must be supported by the implementation.

#### Diagram detail

Use actual component names when they improve traceability.

For example, prefer:

```text
UsersController
    ↓
CreateUserUseCase
    ↓
UserRepository
    ↓
Postgres
```

over generic labels such as:

```text
Controller
    ↓
Service
    ↓
Database
```

when the actual implementation names are available and useful.

Do not make the diagram unnecessarily low-level.

The objective is to expose the meaningful execution flow, not every line of code.

#### Mermaid conventions

When the project provides Mermaid styles, colors, node types, subgraphs,
or connection conventions, follow them exactly.

Do not replace project-specific Mermaid conventions with a generic Mermaid style.

When no local convention exists, use the bundled template's Mermaid guide as a
starting point, adapting its illustrative flow to the implementation:

- Use readable Mermaid syntax.
- Group components by meaningful responsibility.
- Keep the flow visually understandable.
- Use consistent node types for processes, decisions, persistence, external
  systems, and outcomes.
- Avoid excessive styling that does not improve comprehension.

#### Diagram accuracy

The diagram must never:

- invent components
- invent services
- invent integrations
- invent validations
- invent database operations
- invent events
- invent error paths
- invent business rules

If an important part of the flow cannot be established, omit it or mark the
uncertainty in the surrounding documentation rather than guessing.

#### Diagram synchronization

Whenever an existing use-case document is updated:

1. Compare the current implementation with the existing diagram.
2. Identify changed execution paths.
3. Update affected nodes, connections, branches, integrations, and outcomes.
4. Remove obsolete components.
5. Ensure the final diagram still matches the implementation.

The flow diagram is part of the documentation and must remain synchronized with
the code.

### 8. Validate and report

Check every documented:

- endpoint
- field
- response
- error
- business rule
- side effect
- event
- integration
- dependency
- flow step
- diagram component
- diagram relationship

against implementation evidence.

Also check:

- links
- paths
- use-case index entries
- local template consistency
- Mermaid syntax when practical
- consistency between prose and diagram

Report unresolved questions and evidence gaps instead of silently guessing.

## Rules

The Skill must:

- Treat source code as the primary authority for implemented behavior.
- Follow real call and dependency relationships across layers and modules.
- Inspect existing documentation before modifying it.
- Preserve valid documentation and make minimal targeted updates.
- Respect the existing `docs/` organization and avoid unnecessary file moves.
- Honor an explicitly selected template; otherwise use the project's local
  template or the bundled template for new documents when none exists.
- Respect project documentation conventions and preserve existing documents.
- Generate a flow diagram by default; respect explicit user overrides and a local
  template that omits diagrams when there is no explicit user override.
- Derive every diagram from the implementation evidence map.
- Keep the diagram synchronized with the documented execution flow.
- Include only sections, branches, components, and diagrams that apply to the
  analyzed use case.
- Distinguish confirmed facts, evidence-based inferences, and unknowns.
- Keep the general overview and use-case index consistent with generated files.
- Preserve the project's Mermaid visual conventions when they exist.

The Skill must not:

- Invent endpoints, parameters, schemas, responses, errors, rules, events,
  integrations, actors, dependencies, infrastructure, or diagram components.
- Treat filenames, class names, comments, README claims, or architecture labels
  as sufficient evidence by themselves.
- Document planned, dead, unreachable, or commented-out behavior as implemented.
- Regenerate all documentation when only a subset changed.
- Replace useful existing content with generic boilerplate.
- Copy the complete use-case template into the Skill definition.
- Replace a project's Mermaid conventions with unrelated visual conventions.
- Claim that an architecture or security guarantee exists without implementation
  evidence.
- Add diagrams merely for visual decoration.
- Omit a default or locally required flow diagram without a user override or a
  project-local template that excludes it.
- Simplify a documented flow in a way that removes meaningful business,
  persistence, integration, validation, or error behavior.

## Constraints

- The Skill is read-first: inspect and form an evidence map before writing files.
- The Skill is portable across backend languages, frameworks, architectures,
  persistence technologies, infrastructure providers, messaging systems, and
  documentation conventions.
- Documentation must remain in English unless the user or analyzed project's
  convention specifies another language.
- Do not move source or documentation files unless explicitly requested.
- If an implementation detail cannot be established, use an explicit uncertainty
  note and name the missing evidence.
- Do not execute destructive commands or modify application source code as part of
  documentation generation.
- Keep generated documentation proportional to the evidence and complexity of the
  backend.
- Except for the `docs/main.md` overview contract, do not require a specific
  documentation directory or template filename.
- Do not require a specific architecture or framework.
- Respect applicable project diagram conventions and existing template structure;
  use Mermaid by default when no other format is selected.

## Tools

### Required

Use repository file-search and file-reading tools to inspect:

- implementation
- configuration
- tests
- existing documentation
- local documentation templates

before editing documentation.

### Optional

- Version-control diff tools may be used to identify changed implementation and
  documentation areas for incremental updates.
- Language-aware search, static analysis, test runners, schema inspectors, or
  Mermaid validation may be used when available and safe to corroborate behavior.

Do not run builds, tests, servers, migrations, or external services when they are
not needed to establish documentation facts.

Never treat a tool's generated output as stronger evidence than the implementation
without checking its source.

## Composition

### Upstream Skills

Repository or software-analysis Skills may provide an inventory or architectural
analysis, but this Skill must verify claims against the code before documenting
them.

### Downstream Skills

Documentation QA or technical-writing Skills may review clarity, links, Mermaid
syntax, and formatting after this Skill produces the evidence-based content.

## Quality Criteria

The result is valid when:

- [ ] `docs/main.md` exists or was reviewed and updated only where implementation
      evidence justified a change.
- [ ] Each documented use case maps to a real entry point or confirmed application
      flow in the backend.
- [ ] Every endpoint, input, output, error, side effect, event, and integration is
      traceable to code, configuration, tests, or clearly labeled corroborating
      evidence.
- [ ] Unsupported facts are marked unresolved or omitted rather than invented.
- [ ] Existing valid documentation was preserved and contradictory content was
      corrected.
- [ ] Relevant specifications, composed routes and use-case documentation were
      compared; conflicts and unknown authority are disclosed without silently
      changing a specification or implementation.
- [ ] The project's discovered documentation organization and local template or
      convention were respected.
- [ ] The general document links to the actual use-case documentation and its index
      is consistent.
- [ ] Every use case has a flow diagram by default, unless the user requests its
      omission or an applicable project-local template excludes it.
- [ ] Every flow diagram reflects the actual implementation path.
- [ ] Diagram nodes and relationships are supported by implementation evidence.
- [ ] When a diagram is included, meaningful validations, decisions, integrations,
      persistence operations, events, and error paths are represented when evidenced.
- [ ] Mermaid follows the project's local visual and structural conventions when
      such conventions exist.
- [ ] The prose and diagram describe the same execution flow.
- [ ] Generated examples do not misrepresent undocumented contracts as facts.
- [ ] The change summary identifies meaningful updates and remaining evidence gaps.

## Examples

See [Usage examples](references/usage-examples.md) for REST tracing, missing
evidence, diagram synchronization, and contract conflict scenarios.

## Validation

Before returning the result:

1. Verify that the requested backend scope and current documentation structure were
   inspected.

2. Verify that the implementation inventory and use-case traces are based on real
   relationships rather than naming conventions alone.

3. Verify that `docs/main.md` and the discovered use-case documents contain only
   applicable, evidence-backed sections.

4. Verify that changed documentation preserves valid existing information and
   removes or qualifies contradicted claims.

5. Verify that all documented contracts, errors, side effects, events,
   integrations, and dependencies can be traced to evidence or are explicitly
   unresolved.

6. Verify that each use case has the default diagram or a documented applicable
   omission, and that its format follows the user request or project convention.

7. Verify that every Mermaid diagram reflects the actual implementation flow.

8. Verify that diagram decisions, branches, persistence operations, events,
   integrations, success paths, and relevant error paths are supported by code.

9. Verify that the diagram follows the project's local Mermaid conventions when
   those conventions exist.

10. Verify that the prose and diagram are consistent with each other.

11. Verify that links, paths, indexes, and diagrams are consistent where validation
    is available.

12. Verify that the final change summary includes unresolved evidence gaps.

> This Skill documents implemented backend behavior. It does not define a future
> architecture or replace a formal API specification.
