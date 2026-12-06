# Testing practices

## Discovery and planning

Inspect manifests, lockfiles, test directories, configuration, scripts and CI before recommendations. Report detected tools, evidenced versions, commands, scope and gaps. A declared dependency is not a successful run. Distinguish absence from an uninspected area. Map risks to levels, fixtures, data, dependencies, owners, entry and exit criteria. Existing suitable conventions take precedence.

For new tools evaluate language, platform, environment, license, maintenance, team skills and compatibility. Prefer Vitest for compatible JS/TS unit tests, Playwright for compatible web/API, k6 for suitable performance, Stryker for supported mutation targets and Maestro for compatible mobile flows. Offer alternatives when unsuitable. Never install based on a recommendation alone.

## Techniques

- Manual: derive positive, negative, boundary, permission and error paths from sourced criteria; label speculative behavior.
- Unit/TDD: isolate behavior, use meaningful assertions and deterministic fixtures. With permission use red, green, refactor and record actual runs. Product changes need separate explicit authorization.
- Integration/API: define boundaries, contracts, controlled dependencies, authentication, idempotency and cleanup. Check status, payload, errors and meaningful side effects; redact credentials.
- Web/mobile E2E: select critical journeys, supported browsers/devices, stable selectors, observable waits, isolation and actionable evidence. Record device and versions when known.
- Regression: select impacted and high-risk cases based on change evidence and a justified baseline; distinguish selection from complete regression.
- Performance: smoke validates a small workload; load assesses expected traffic; stress exceeds capacity; spike changes demand abruptly; soak sustains load. Define safe target, shape, rate/users, ramp, duration, thresholds, monitoring, stop/rollback and cleanup. Require explicit authorization and limits for every load run, including smoke. Capture percentiles with units, errors, throughput, duration and resources only when measured.
- Mutation: identify supported scope, operators, timeouts and exclusions; calculate killed / valid non-equivalent mutants only when tool semantics justify it. Report survivors, timeouts and unassessed mutants.

## Coverage and gates

Identify metric, source, version, time, scope, numerator/denominator, exclusions and threshold provenance. Keep line, branch, function and requirement coverage separate. Apply only agreed or existing policy: fail if any measured mandatory check violates it; pass if all applicable checks are measured and meet it; unknown if required evidence or policy is missing. Report missing evidence alongside failures. Report skipped and flaky tests, sample size and stale data when known. Do not impose universal thresholds.
