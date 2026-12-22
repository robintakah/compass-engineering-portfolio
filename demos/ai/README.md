# Structured-output evaluation
An offline evaluator for fictional evidence-grounded assistant responses. It validates schema, citation identifiers and allowed decisions, with abstention when evidence is absent. It does not call a model, assess textual entailment, train an LLM or implement RAG.
Example prompt for an external/manual exercise: Given the fictional evidence IDs E1 and E2, respond with JSON containing only decision and evidence_ids. Select supported only when evidence is available; otherwise abstain with no IDs. Do not include confidential data.
```sh
python -B demos/ai/evaluate.py
python -B -m unittest discover -s demos -p "test_*.py" -v
```
