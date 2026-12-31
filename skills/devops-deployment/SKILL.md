---
name: devops-deployment
description: >
  Analyze, design, implement and validate scoped CI/CD, infrastructure and
  application deployment changes across platforms. Use for deployment strategy,
  containers, pipelines, operational readiness or delivery troubleshooting.
metadata:
  version: "1.0.0"
---

# DevOps Deployment

Plan and improve application delivery and its operational foundations using
project evidence, proportionate technology choices and explicit effect limits.

## Purpose

Provide a reusable deployment and delivery capability from small projects to
enterprise systems without assuming a language, architecture, platform or host.

## When to use

Use for deployment strategy, CI/CD, container configuration, infrastructure
as code (IaC), environment management, delivery diagnostics or production
readiness. Select the mode from the request:

- **Direct:** perform the scoped request when its target and authority are clear.
- **Guided:** compare viable strategies and help resolve consequential choices.
- **Automatic:** accept a calling agent or workflow's explicit scope, decisions,
  inputs and permissions; apply the same checks and boundaries. A reference does
  not install this Skill, authorize effects or establish host support.

For inspection or review requests, report without changing files. Implement
only changes authorized by the request; a strategy recommendation alone does
not authorize implementation.

## When not to use

Do not replace project setup, architecture design, specialist security review,
test design, database design, requirements or specification ownership, diagram
engineering, or independent code review. Supply scoped evidence and handoffs.
Do not claim certification or production readiness from configuration alone.

## Inputs

- Required: target project or supplied evidence, objective and authorized scope;
  infer mode from the request when possible.
- Optional: existing instructions, `.agents/` context, architecture and
  specifications, delivery configuration, environments, workload, budget,
  availability and recovery targets, compliance constraints, provider choices,
  test evidence, intended artifacts and output language.
- Inspect accessible context before asking. Label assumptions and unknowns.
  If a material decision cannot be inferred or was not delegated, explain its
  impact, recommend options and ask a focused question. Continue independent
  analysis while waiting; do not treat silence as a choice or permission.

## Outputs

Produce only requested, useful outputs: a strategy or diagnosis; Dockerfiles,
Compose, CI/CD, IaC or deployment configuration; secret-free environment
templates; environment, release, migration, backup and rollback guidance;
technical documentation; diagrams through `diagram-engineering`; or a
production readiness checklist. Use existing authoritative project locations.
Project-specific deployment context may live in an existing
`.agents/deployment/`; do not assume it exists or create a directory taxonomy.

For reports, distinguish findings, severity and rationale, evidence and its
location, impact, recommendations, and pending verification. Label observed,
reported, inferred and proposed states, and identify scope and limitations.
Use Markdown or HTML only when useful or requested. Respect the existing design
system, including JAC when appropriate. Keep temporary reports outside version
control using existing policies or a narrow rule only if necessary.

## Workflow

1. **Bound the work.** Identify mode, target, affected environments, requested
   effects, scope and available permissions. Inspect repository guidance and
   relevant `.agents/` architecture, specifications, testing, security and
   deployment context; preserve authoritative sources and local changes.
2. **Inspect before changing.** Examine relevant manifests, build and test
   commands, CI/CD, container and infrastructure configuration, environments,
   dependency and release practices, health checks, logging and operational
   evidence. Do not read or print secret values. Trace the current delivery path;
   distinguish configuration from evidence of execution and record gaps.
3. **Choose a proportionate strategy.** Preserve suitable infrastructure and
   tools. For an undefined strategy, compare applicable enterprise cloud,
   economical PaaS, self-hosted/open source, mobile distribution and an
   evidence-based automatic recommendation. Mobile is applicable to mobile
   products; mark irrelevant options accordingly. Explain benefits, drawbacks,
   operational complexity and estimated costs with currency, period, workload,
   region, assumptions, price date and source. Use current official pricing if
   accessible; otherwise mark costs unknown or illustrative and identify what
   is needed for an estimate. Include compute, storage, network, operations and
   relevant build, license and scaling costs; do not invent fixed prices.
   Recommend based on budget, security, scaling, availability, team capacity and
   recovery needs. If a choice affects implementation and is unresolved, ask;
   a caller's explicit delegation to choose permits a bounded recommendation and
   selection, but does not grant remote or cost-incurring authority.
4. **Design the delivery path.** For the scope, define build and test stages,
   coverage and quality/security gates where meaningful, artifact provenance
   and publication, environment promotion and least-privilege access. Address
   configuration and secret injection, versioning, compatibility, migrations,
   backups and restore, rollback, health checks, logs, metrics, alerts and
   operational ownership as relevant. Make tradeoffs and gaps explicit; do not
   invent thresholds, guarantees or provider features.
5. **Implement only authorized local changes.** Reuse current build tools and
   platform conventions. Adapt Docker, Compose, pipeline and IaC definitions to
   actual entry points, runtime and platform. Prefer minimal images and build
   contexts, pinned dependencies where appropriate, least privilege and safe
   defaults; never embed secrets. Configure gates only when supported by actual
   tooling and do not silently disable existing controls. Describe placeholders,
   prerequisites and the remote actions a pipeline would trigger.
6. **Validate proportionately.** Use available, safe, scoped checks such as
   configuration parsing, static linting and existing project tests, subject to
   their effects and authority. Inspect commands before running them: builds,
   image pulls, tests, IaC plans and pipeline triggers can reach networks,
   change state or incur cost. Do not run them without the necessary authority.
   Validate container and mobile builds or deployment behavior only where the
   tools, environment and permissions actually allow it. Check recovery and
   health behavior with evidence, not just presence of configuration.
7. **Report and hand off.** Record changed files, decisions, findings, checks
   actually run and their outcomes, skipped checks, risks, assumptions and
   remaining approvals. Readiness is conditional on evidenced criteria; mark
   unavailable checks not assessed. Provide next actions and specialist handoffs.

## Rules and constraints

- Do not deploy, create or change remote resources, publish artifacts, trigger
  remote pipelines, perform destructive operations, run production migrations,
  incur costs or commit/push without explicit authorization for those effects.
  Saved configuration that can trigger later remote actions must clearly state
  that effect; do not trigger it as part of validation without authorization.
- Do not request, expose, log, copy or commit secret values. If encountered,
  report only location and type and recommend appropriate owner-led rotation.
- Prefer the existing stack. AWS is an enterprise reference, with Azure and
  Google Cloud alternatives; GitHub Actions, Azure DevOps, Docker, Compose,
  Kubernetes, ECS, Terraform, AWS CDK, CloudFormation, Railway, Render,
  Vercel, Supabase, Linux, Coolify, Expo EAS, SonarQube, SonarCloud,
  OpenTelemetry, Prometheus, Grafana and Dynatrace are optional references,
  not requirements. Select managed orchestration only when justified.
- No CLI, agent, dependency, provider account or new tool is required. Use
  existing tools when suitable; Node.js is an option for justified automation.
  Do not install dependencies merely to validate the Skill's output.
- Preserve Unicode in generated artifacts; verify any shell write path with
  representative non-ASCII text and inspect saved files for corruption. Follow
  the requested artifact language and project conventions.

## Composition

These are optional handoffs, not assumed installations or delegated authority:

| Capability | Handoff |
| --- | --- |
| `agentic-project-setup` | Consume repository context and established instruction locations. |
| `requirements-engineering`, `spec-driven-development` | Consume requirements and change scope; return deployment constraints and verification evidence. |
| `software-architecture-design`, `architecture-documentation` | Exchange constraints and current/proposed architecture evidence; preserve ownership of architecture decisions and documentation. |
| `diagram-engineering` | Provide evidence, scope, proposed/current status, diagram type and format if already selected. Honor its explicit selection rule if missing; if unavailable, report the limitation without claiming validation. |
| `software-testing` | Hand off test strategy and results; use existing checks for delivery gates. |
| `database-design` | Hand off schema, migration and recovery design; coordinate deployment sequencing. |
| `application-security-review` | Hand off specialist security assessment and evidence; no security approval is implied. |
| `code-review` | Request independent review when available; its review is read-only. |

## Quality criteria

- [ ] Scope, mode, authority, existing delivery evidence and unknowns are clear.
- [ ] Strategy and cost assumptions fit the project and preserve suitable tools.
- [ ] Changes are scoped, maintainable, secret-free and respect effect boundaries.
- [ ] Applicable promotion, recovery, observability and operational gaps are visible.
- [ ] Findings cite evidence, severity, recommendations and pending verification.
- [ ] Claims and readiness status reflect checks actually performed and their limits.
- [ ] Related capabilities retain ownership and outputs use project conventions.

## Validation

Inspect the evidence and changed files against the criteria above. Check links,
placeholder values, permissions, exposure of secrets, pipeline triggers and
configuration consistency. Run only safe available checks within authorized
scope; report commands and results, and distinguish static inspection from
builds, deployments, recovery exercises and production operation. Do not report
an unexecuted example as a successful test.

## Examples

See the bilingual [usage guide](examples/usage.md) for a copyable request and
the [strategy scenarios](examples/strategy-scenarios.md) for AWS, economical
PaaS, self-hosted Docker, mobile and automated handoff illustrations.
