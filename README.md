# COMPASS Engineering Portfolio
**Robin Takah | Software Engineer & Solution Architect | Data Science & Applied AI**

A professional engineering portfolio accompanying COMPASS, a proprietary modular software product. Career is its first module. Future expansion is planned; no future module implementation is claimed here.

**The product is private.** This independent repository contains original, synthetic reference implementations and sanitised descriptions of recorded Career engineering work. It contains no private product code, database schemas, customer information, deployment identifiers or internal evidence links.

## Engineering highlights
The following Career release-candidate evidence was recorded in the 19 December 2026 internal assessment, not executed by this public repository:
- **618 passing Jest tests across 32 suites** (offline Windows Sandbox candidate run).
- **Four dependency audit scopes with zero reported findings** at the scanning checkpoint.
- **10 OpenAPI operations and six successful negative validation checks**.
- **Two successful HTTP 200 production API smoke checks** for a controlled exact-commit release.
- **900 of 900 inventoried engineering evidence files restored and integrity verified**.

See the [scoped metrics register](docs/verification/metrics.md) for dates, limitations and additional metrics. Frontend lint and production build passed; a frontend unit/E2E test total is not established. These are owner-held assessment records, not a public audit or a claim of complete product readiness.

## Explore
| Area | Evidence |
|---|---|
| Architecture | [Product concept](docs/architecture/product.md), [layered API](docs/architecture/layers.md), [data flow](docs/architecture/data-flow.md), [delivery and recovery](docs/architecture/delivery.md), [ADR example](docs/architecture/adr-001.md) |
| Case studies | [Engineering case studies](docs/case-studies/README.md) |
| Backend and frontend | [Runnable local reference application](demos/backend/README.md), [browser dashboard](demos/frontend/README.md), [OpenAPI](demos/backend/openapi.json) |
| Data and algorithms | [Synthetic ingestion, validation, provenance](demos/data/README.md) |
| Database | [Independent PostgreSQL schema example](demos/database/README.md) (not executed by CI) |
| Applied AI | [Offline structured-output evaluation demonstration](demos/ai/README.md) (no model or external API) |
| Resilience | [Synthetic backup and recovery verification](demos/resilience/README.md) |
| Quality and security | [Verification instructions](docs/verification/README.md), [release controls](docs/verification/release-checklist.md), [security policy](SECURITY.md) |

## Reproduce the examples
Prerequisites: Node.js 22 or later and Python 3.11 or later. No npm/pip installation or credentials required.

```sh
node --test demos/backend/api.test.mjs demos/frontend/view.test.mjs
python -B -m unittest discover -s demos -p "test_*.py" -v
node demos/backend/server.mjs
```

Visit http://127.0.0.1:8080 for the synthetic dashboard. Stop the server with Ctrl+C. It is deliberately local-only and not a production identity service.

CI runs these same tests on pushes and pull requests. Public reference tests are separate from the historical Career metrics.

## Contact
- [GitHub](https://github.com/robintakah)
- [LinkedIn](https://www.linkedin.com/in/robin-takah-tech/)

Open to international and remote opportunities in software engineering, data engineering, AI and related technology disciplines.
