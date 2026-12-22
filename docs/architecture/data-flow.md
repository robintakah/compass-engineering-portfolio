# Synthetic data flow
```mermaid
flowchart LR
    I["Invented asset records"] --> V["Schema and duplicate validation"]
    V --> N["Normalization"]
    N --> H["Deterministic SHA-256 provenance"]
    H --> O["Validated records"]
    V --> X["Reject invalid records"]
```
Demonstrates data engineering concepts with a fictional inventory rather than recruitment data. No proprietary scoring or evidence schema is used.
