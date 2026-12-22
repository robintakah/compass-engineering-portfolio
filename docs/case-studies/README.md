# Selected engineering case studies
These sanitised summaries describe owner-held Career engineering evidence assessed on 19 December 2026, not the public code. Demonstrations and private achievements must not be conflated.

## 1. Modular architecture and API boundaries
**Problem:** maintainable recruitment workflows with separable application responsibilities.
**Approach:** API, service and repository separation; structured validation and controlled data mapping.
**Outcome:** implementation records for Career workflows and regression evidence. Cross-module reuse is not established.
**Interview:** explain dependency direction, test isolation and the trade-off between modularity and complexity.

## 2. Reproducible offline release verification
**Problem:** a native runtime component prevented the test runner from starting in an isolated environment.
**Approach:** narrow the failure through runtime and resolution checks, qualify the prerequisite and rerun using disposable test fixtures without changing tested lockfiles.
**Outcome:** 618/618 backend tests, 32/32 suites, plus offline frontend lint and production build in the scoped run.
**Interview:** distinguish a missing JavaScript module from native loading failure; explain reproducibility boundaries.

## 3. Software supply-chain remediation
**Problem:** dependencies needed security remediation without unrelated major-version changes.
**Approach:** controlled dependency changes, clean installation and separate full/runtime-only audits for both components.
**Outcome:** four audit scopes reported zero findings at the time. This is not a claim of vulnerability-free software.
**Interview:** explain transitive dependencies, lockfiles and why advisory findings change over time.

## 4. API contract assurance
**Problem:** ensure documentation operations and verifier behavior are consistent.
**Approach:** compare default and custom configurations and run negative validation checks.
**Outcome:** ten documented operations, two equivalence scenarios and six successful negative checks.
**Interview:** explain contract validation vs runtime behavior and negative cases.

## 5. Controlled release delivery
**Problem:** ensure tested changes match the deployed release.
**Approach:** use CI and confirm the deployed commit, then perform scoped smoke checks.
**Outcome:** exact-commit Career API delivery and two HTTP 200 checks. This was not a complete ecosystem launch.
**Interview:** discuss release gates, rollback evidence and smoke-test limitations.

## 6. Engineering evidence resilience
**Problem:** preservation is insufficient without restoration proof.
**Approach:** inventory engineering evidence and validate the restored paths, sizes and SHA-256 hashes in a separated location.
**Outcome:** 900/900 inventoried evidence files restored and verified; no claim of complete machine or hosted database recovery.
**Interview:** design a checksum manifest and discuss the limits of content hashes.

## 7. Documentation quality and traceability
**Problem:** ensure internal engineering documents have coherent links and disclose limitations.
**Approach:** automated and manual checks, link repair and review.
**Outcome:** recorded draft review scope of 28 documents, five link repairs and 12 references verified. Final acceptance of the draft was not established.
**Interview:** discuss traceability, editorial QA and review gates.

## 8. Structured AI engineering workflow
**Problem:** evaluate whether AI-assisted engineering outputs meet explicit requirements.
**Approach:** configure domain-specific instructions, knowledge integration, structured outputs and acceptance checks.
**Outcome:** a supporting engineering workstream, not production application AI. Quantitative historical assistant claims are omitted pending primary evidence and disclosure approval.
**Interview:** explain human oversight, evaluation criteria and failure modes. The independent offline evaluator is not a trained model or RAG system.
