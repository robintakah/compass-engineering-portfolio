import hashlib
import json

def ingest(records):
    seen = set()
    result = []
    for entry in records:
        if not isinstance(entry,dict) or set(entry) != {"id","name","category"}:
            raise ValueError("invalid fields")
        if not all(isinstance(x,str) and x.strip() for x in entry.values()):
            raise ValueError("invalid value")
        row = {k:v.strip() for k,v in entry.items()}
        row["category"] = row["category"].lower()
        if row["category"] not in {"tool","book"} or row["id"] in seen:
            raise ValueError("invalid category or duplicate")
        seen.add(row["id"])
        digest = hashlib.sha256(json.dumps(row,sort_keys=True,separators=(",",":")).encode()).hexdigest()
        result.append({**row,"content_sha256":digest})
    return sorted(result,key=lambda x:x["id"])

if __name__ == "__main__":
    print(json.dumps(ingest([{"id":"F-01","name":" Fictional guide ","category":"BOOK"}]),indent=2))
