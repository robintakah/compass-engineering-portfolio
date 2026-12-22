# Product boundary (conceptual)
This abstract public diagram is not an implementation map.
```mermaid
flowchart TD
    P["COMPASS - private modular product"] --> C["Career - first module"]
    P -.-> F["Future modules - planned"]
    C --> A["Architectural foundations"]
    P -. "IP and disclosure review" .-> R["Independent public portfolio"]
```
Career is the currently developed module. Future modules, including Opportunities, remain planned; cross-module reuse and integration are not established.
