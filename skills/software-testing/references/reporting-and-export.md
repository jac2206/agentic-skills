# Reporting and export

## Report

Use the [report scaffold](../templates/report.html) as an offline starting point. Populate only verified, sanitized data; escape HTML and attributes and avoid executable input, external assets and network requests. Retain responsive layout, contrast, keyboard controls, labels, text alternatives, visible focus and non-color status. Include scope, time, sources and limitations. Add indicators, accessible charts with values and denominators, coverage, test-type outcomes, performance units/workload, gates/policy, defects, evidence, filters and recommendations when supported; mark missing data `unknown` or `not run`. Label totals that do not change with filters. Never claim visual or interactive validation without checking.

Use a unique owned temporary directory outside the target for VS Code or browser review and provide its absolute path. Persistent artifacts require an authorized path and retention policy. Static HTML has no automatic CI integration. If a preview blocks scripts, use a trusted browser; do not weaken security settings.

## Formats

Markdown: definitions and runs in separate tables or documents. JSON: separate `cases`, `runs` and `traceability` arrays, preserving IDs, step arrays, statuses and explicit nulls. CSV: separate UTF-8 case, step, run and matrix tables linked by IDs; quote commas, quotes and line breaks. XLSX: separate sheets for these tables; preserve identifiers as text, dates and Unicode. Use an available compatible library or application; otherwise report XLSX blocked rather than installing or renaming CSV. Parse exports and compare records and fields, disclosing losses and sanitization. Neutralize spreadsheet formula-significant prefixes in untrusted cells and disclose the transformation.

## Azure Test Plans manual import

Before export consult Microsoft's current [bulk import/export documentation](https://learn.microsoft.com/en-us/azure/devops/test/bulk-import-export-test-cases). Confirm Services versus Server behavior and destination process, area path, assigned identity and allowed state from project evidence or the user; never guess. Use UTF-8 CSV with exact headers: `ID,Work Item Type,Title,Test Step,Step Action,Step Expected,Area Path,Assigned To,State`. For new cases leave ID blank, use exact `Test Case`, repeat title and non-step fields per step row and number steps sequentially. Existing IDs update cases and require explicit authorization for that intended import. Microsoft documents Server does not require Area Path; retain or omit as appropriate. Verify current wizard and process rules, escaping and all rows. This is a manual import proposal, not proof of import. Keep case IDs, requirements, preconditions, results, evidence and unsupported fields in companion exports; do not claim they are imported. No remote integration or upload.
