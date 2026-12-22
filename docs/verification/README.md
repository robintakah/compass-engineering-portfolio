# Public verification
From the repository root, run:
```sh
node --test demos/backend/api.test.mjs demos/frontend/view.test.mjs
python -B -m unittest discover -s demos -p "test_*.py" -v
```
CI executes the same commands on a fresh checkout. No third-party npm/pip packages are installed. The SQL sample and manual browser walkthrough are not covered by these tests. The Node and Python runtime supply chains are external prerequisites.
