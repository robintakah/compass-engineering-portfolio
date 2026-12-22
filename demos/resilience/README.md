# Synthetic recovery and integrity demonstration
Creates fictional files in a temporary sandbox, inventories relative paths, sizes and SHA-256, copies to a new location and verifies the resulting inventory. No user files or existing backup folders are accessed. Content integrity is not authenticity or disaster recovery certification.
```sh
python -B demos/resilience/recovery.py
```
