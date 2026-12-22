# Recorded private engineering metrics
Assessment date: 19 December 2026. All results below are checkpoint-specific, scoped to Career or supporting engineering infrastructure. The private execution evidence is held by the owner; raw reports and private commit identifiers are intentionally excluded. The assessment was incomplete overall.

| Metric | Recorded result | Scope / qualification |
|---|---:|---|
| Backend tests | 618/618 | Offline patched Career release-candidate run; Node 22, Windows Sandbox, test-only configuration |
| Backend suites | 32/32 | Same run |
| Frontend checks | Lint and production build passed | Offline Next.js build; not a frontend unit/E2E count |
| Dependency audits | 4 scopes, 0 findings | Full/runtime-only audits of both tested lockfiles at that time |
| OpenAPI operations | 10 | Recorded deployed specification |
| Negative API validation checks | 6/6 | Candidate verification |
| API equivalence scenarios | 2 | Default and custom configurations |
| Offline install | 402 backend; 363 frontend packages | Tested lockfiles; lifecycle scripts disabled |
| Release smoke checks | 2 HTTP 200 | Exact-commit Career API deployment, status/version only |
| Evidence recovery | 900/900 files | Inventoried engineering files, verified path, size and SHA-256 |
| Backup comparison | 1,176 matching files | Specific runtime source comparison; distinct from recovery inventory |
| Documentation review | 28 documents; 5 links repaired; 12 references verified | Draft review, acceptance not established |

Historical counts and comparison percentages are omitted because the assessment notes that scopes differ. No verified frontend automated unit/E2E total, application uptime, production model accuracy, commercial impact, complete system security, or ecosystem-wide scalability is claimed.

Public tests in this repository establish the behavior of original reference samples only. They must never be added to the figures above.
