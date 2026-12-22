# Public release checklist
This document describes required controls, not completed approvals.

- Confirm rights, individual contribution, and approval of each public metric and diagram.
- Review all included text, code, synthetic records, links and license.
- Confirm there are no real records, secrets, private paths, internal URLs, raw evidence or private Git history.
- Use the independent repository; no forks or private-product copies.
- Execute Node and Python suites and review CI on the exact staged commit.
- Scan files and Git history for secrets; inspect workflow logs before public release.
- Treat any discovered secret as compromised and stop for remediation.
- Review GitHub repository visibility consequences, then obtain explicit release approval.
- Verify anonymous public repository availability; add URL to CV only after that succeeds.
- Keep ongoing metrics checkpoint-specific; review future changes before public push.
