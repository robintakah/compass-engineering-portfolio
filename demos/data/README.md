# Independent synthetic ingestion pipeline
Normalise invented asset records, validate required fields, reject duplicates and attach SHA-256 content provenance. No Career data model or ranking logic is used.
```sh
python -B demos/data/pipeline.py
python -B -m unittest discover -s demos -p "test_*.py" -v
```
