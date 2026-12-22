# Controlled delivery and recovery
```mermaid
flowchart TD
    PR["Pull request"] --> CI["Test and build checks"]
    CI --> A["Review and acceptance"]
    A --> D["Exact-commit release"]
    D --> S["Smoke verification"]
    S --> E["Release evidence"]
```
Illustrates the recorded delivery approach, not the public demo's deployment configuration.
```mermaid
flowchart LR
    A["Inventoried files"] --> B["Path, size, SHA-256 manifest"]
    B --> C["Separate preserved copy"]
    C --> D["Isolated restoration"]
    D --> E{"Hashes match?"}
    E -->|Yes| F["Verified scope"]
    E -->|No| G["Stop and investigate"]
```
