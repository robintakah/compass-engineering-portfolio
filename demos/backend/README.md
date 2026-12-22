# Synthetic asset search API
This intentionally dependency-free Node HTTP example demonstrates role-restricted read and write operations, ephemeral signed demo tokens, validation, output allowlisting and deterministic sorting. It is not the COMPASS API or an Express implementation. Run locally only: the token endpoint lets a local reviewer select a fictional role and does not authenticate real identities. No persistence or real accounts are used.
```sh
node --test demos/backend/api.test.mjs
node demos/backend/server.mjs
```
Browse the local-only dashboard at `http://127.0.0.1:8080`. See the adjacent OpenAPI file for the example contract.

Prefer not to run a local server? Try the [public browser-only synthetic demo](https://robintakah.github.io/compass-engineering-portfolio/demo/). Its role selection is a simulation, not real API authentication or a hosted Node backend.
