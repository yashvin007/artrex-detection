# Incident response playbook

1. **Triage:** confirm the event, source, account and time. Check for an approved change.
2. **Severity:** critical if access succeeded or a web service changed privileges.
3. **Contain, remove, recover.**
4. **Record:** timeline, actions, evidence, lessons learned.

| Alert | Contain | Remove and recover |
|---|---|---|
| D1 | Block source, lock affected accounts | Reset passwords, end sessions, enable MFA |
| D2 | Block source, restrict the page | Patch, check logs for success |
| D3 | Isolate server, preserve the file | Remove shell, rebuild from a clean copy |
| D4 | Remove membership, disable account | Review all admin accounts |
| D5 | Block destination, isolate host | Find the process, assess data sent |

**Automation:** decide which containment steps run automatically and which need human approval.

**Reporting (real organisations in India):** CERT-In's April 2022 directions require listed incidents to be reported within 6 hours of noticing them. Simulated lab events are not reportable.
