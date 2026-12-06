# Illustrative API test case

This fictional example assumes an isolated service contract explicitly defines:
`POST /sessions` accepts `username` and `password` and responds 200 with a
`refreshToken`; `POST /sessions/logout` accepts that token and responds 204;
`POST /sessions/refresh` accepts the same token and responds 401 once it is
revoked. These are invented example requirements, not facts about any project.

- **ID / version:** TC-SESSION-001 / 1
- **Name:** Reject a refresh token after sign-out
- **Description / objective:** Verify that a signed-out session cannot be refreshed.
- **Requirement / user story and source:** Fictional session contract above.
- **Acceptance criterion and source:** Logout revokes the refresh token, fictional contract above.
- **Test type:** API functional.
- **Priority / rationale:** Proposed High; session revocation protects access.
- **Preconditions / setup:** Isolated service available at `<base-url>`; an active synthetic user is provisioned by the target environment's authorized fixture procedure. If the URL or procedure is unknown, this case is blocked until supplied.
- **Test data:** Synthetic username `qa-user@example.test`; obtain its synthetic password securely from the authorized fixture. Do not record passwords or token values in evidence.
- **Automation status:** planned.
- **Automation / performance candidate:** API automation candidate; performance requires a separate plan.

| Step | Action | Expected result |
| --- | --- | --- |
| 1 | Send `POST <base-url>/sessions` with `Content-Type: application/json` and body `{"username":"qa-user@example.test","password":"<fixture-password>"}`. Retain the returned `refreshToken` only in memory as `<refresh-token>`. | HTTP 200; response includes a nonempty `refreshToken`, as stated in the fictional contract. |
| 2 | Send `POST <base-url>/sessions/logout` with `Content-Type: application/json` and body `{"refreshToken":"<refresh-token>"}`. | HTTP 204, as stated in the fictional contract. |
| 3 | Send `POST <base-url>/sessions/refresh` with `Content-Type: application/json` and body `{"refreshToken":"<refresh-token>"}`. | HTTP 401, as stated in the fictional contract. |

- **Final expected result:** The same refresh token is rejected after logout.
- **Actual result:** Not run.
- **Execution status:** Blocked until the base URL and fixture procedure are supplied.
- **Observations / evidence / defects:** None recorded.
- **Cleanup:** Discard the in-memory token and remove the synthetic user using the environment's authorized procedure.

Illustrative scenario; not executed. Actual results, evidence and defect links
belong in a separate run record.
