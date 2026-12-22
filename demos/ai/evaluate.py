import json

def evaluate(output, allowed_ids):
    if not isinstance(output,dict) or set(output)!={"decision","evidence_ids"}:
        return False
    ids=output["evidence_ids"]
    if not isinstance(ids,list) or not all(isinstance(x,str) for x in ids):
        return False
    if len(ids)!=len(set(ids)) or not set(ids)<=set(allowed_ids):
        return False
    decision=output["decision"]
    return (decision=="supported" and bool(ids)) or (decision=="abstain" and not ids)

if __name__=="__main__":
    cases=[({"decision":"supported","evidence_ids":["E1"]},True),({"decision":"supported","evidence_ids":["unknown"]},False),({"decision":"abstain","evidence_ids":[]},True)]
    print(json.dumps([{"accepted":evaluate(result,{"E1","E2"}),"expected":expected} for result,expected in cases],indent=2))
