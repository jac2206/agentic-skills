# Illustrative test case

This fictional example assumes a supplied requirement says that an active user
with valid credentials can sign in and reach a dashboard. It is not evidence of
any project's behavior or a test execution. Replace the fictional identifiers,
data and expectations with verified project sources when creating real cases.

- **ID / version:** TC-LOGIN-001 / 1
- **Name:** Successful sign-in with valid credentials
- **Description / objective:** Verify that an active registered user can sign in.
- **Requirement / user story and source:** HU-Login, fictional requirement above.
- **Acceptance criterion and source:** Valid credentials allow access to the dashboard, fictional requirement above.
- **Test type:** Manual functional.
- **Priority / rationale:** Proposed High; sign-in gates access to the application.
- **Preconditions / setup:** A fictional active user is registered in an isolated test environment.
- **Test data:** Username `test.user@example.test`; password supplied securely through the test fixture. Both are synthetic; fixture setup must be defined for the target project.
- **Automation status:** planned.
- **Automation / performance candidate:** Functional automation candidate; performance workload and limits require a separate authorized plan.

| Step | Action | Expected result |
| --- | --- | --- |
| 1 | Enter `test.user@example.test` in the username field. | The username appears in the field. |
| 2 | Enter the synthetic fixture password. | The password field masks the input. |
| 3 | Select Sign in. | Access is granted and the dashboard appears. |

- **Final expected result:** The active user reaches the dashboard.
- **Actual result:** Not run.
- **Execution status:** Not run.
- **Observations / evidence / defects:** None recorded.
- **Cleanup:** Remove the temporary user according to the environment's authorized procedure.

The masking expectation is a fictional assumption for this example; verify it
against the real project rather than treating it as a universal requirement.
Execution status: not run; actual results would be stored separately.
