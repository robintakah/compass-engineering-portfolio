# Layered service design (reference pattern)
```mermaid
flowchart TD
    UI["Synthetic dashboard"] --> API["HTTP contract and validation"]
    API --> AUTH["Demo authorization and token validation"]
    AUTH --> S["Application service"]
    S --> R["Repository interface"]
    R --> D["Synthetic records"]
    T["Unit and contract tests"] --> API
    T --> S
```
The private Career project uses a layered Node.js/Express backend and a Next.js frontend; this public implementation uses Node's built-in HTTP module and a lightweight browser interface to make the example dependency-free. It does not reproduce actual authentication, APIs, routes or storage.
