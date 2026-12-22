# COMPASS Engineering Portfolio
**Robin Takah | Software Engineer & Solution Architect | Data Science & Applied AI**

A professional engineering portfolio accompanying COMPASS, a proprietary modular software product. Career is its first module. Future expansion is planned; no future module implementation is claimed here.

**The product is private.** This independent repository contains original, synthetic reference implementations and sanitised descriptions of recorded Career engineering work. It contains no private product code, database schemas, customer information, deployment identifiers or internal evidence links.

[![Public portfolio verification](https://github.com/robintakah/compass-engineering-portfolio/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/robintakah/compass-engineering-portfolio/actions/workflows/ci.yml)

**[Professional portfolio website](https://robintakah.github.io/compass-engineering-portfolio/)** · **[Try the interactive browser demo](https://robintakah.github.io/compass-engineering-portfolio/demo/)** · [Engineering case studies](docs/case-studies/README.md) · [Public sample code](demos/) · [Verified metrics and scope](docs/verification/metrics.md)

## COMPASS product boundary

![Conceptual COMPASS product boundary: Career is the first module; Opportunities is planned; the independent portfolio is separate.](docs/assets/product.svg)

## Engineering highlights
The following Career release-candidate evidence was recorded in the 19 December 2026 internal assessment, not executed by this public repository:
- **618 passing Jest tests across 32 suites** (offline Windows Sandbox candidate run).
- **Four dependency audit scopes with zero reported findings** at the scanning checkpoint.
- **10 OpenAPI operations and six successful negative validation checks**.
- **Two successful HTTP 200 production API smoke checks** for a controlled exact-commit release.
- **900 of 900 inventoried engineering evidence files restored and integrity verified**.

See the [scoped metrics register](docs/verification/metrics.md) for dates, limitations and additional metrics. Frontend lint and production build passed; a frontend unit/E2E test total is not established. These are owner-held assessment records, not a public audit or a claim of complete product readiness.

## Architecture diagrams

These diagrams are original public illustrations, not proprietary implementation maps. Select a diagram to open the corresponding documentation.

| Layered service architecture | Synthetic data flow |
|---|---|
| [![Reference service layers](docs/assets/layers.svg)](docs/architecture/layers.md) | [![Synthetic pipeline](docs/assets/data-flow.svg)](docs/architecture/data-flow.md) |
| **Controlled delivery** | **Verified recovery** |
| [![Controlled delivery flow](docs/assets/delivery.svg)](docs/architecture/delivery.md) | [![Recovery flow](docs/assets/recovery.svg)](docs/architecture/delivery.md) |

The initial published public CI run passed **21/21 independent reference tests** (13 JavaScript, 8 Python). [Original CI evidence](https://github.com/robintakah/compass-engineering-portfolio/actions/runs/51056354295). These tests are separate from the Career figures.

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

## Interactive demo (no installation required)

[Launch the live synthetic asset explorer](https://robintakah.github.io/compass-engineering-portfolio/demo/). Search by name or ID, filter, sort, paginate, simulate Viewer/Editor behavior and create fictional assets. This browser-only demonstration uses no real authentication, backend, persistence or private product code. Its 15 additional model tests are in [tools/demo.test.mjs](tools/demo.test.mjs).

## Reproduce the examples
Prerequisites: Node.js 22 or later and Python 3.11 or later. No npm/pip installation or credentials required.

```sh
node --test demos/backend/api.test.mjs demos/frontend/view.test.mjs
python -B -m unittest discover -s demos -p "test_*.py" -v
node --test tools/demo.test.mjs
node demos/backend/server.mjs
```

After starting the separate Node API, paste `http://127.0.0.1:8080` into your own browser. This loopback address is a local development endpoint, not a public link. Stop the server with Ctrl+C. It is deliberately local-only and not a production identity service. For a browser-only example without installation, use the [public interactive demo](https://robintakah.github.io/compass-engineering-portfolio/demo/).

CI runs these same tests on pushes and pull requests. Public reference tests are separate from the historical Career metrics.

## Contact
- [GitHub](https://github.com/robintakah)
- [LinkedIn](https://www.linkedin.com/in/robin-takah-tech/)

Open to international and remote opportunities in software engineering, data engineering, AI and related technology disciplines.
