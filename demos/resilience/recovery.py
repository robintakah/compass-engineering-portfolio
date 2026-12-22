from pathlib import Path
import hashlib
import shutil
import tempfile

def inventory(root):
    result={}
    for item in sorted(root.rglob("*")):
        if item.is_symlink(): raise ValueError("links not supported")
        if item.is_file():
            data=item.read_bytes()
            result[item.relative_to(root).as_posix()]={"size":len(data),"sha256":hashlib.sha256(data).hexdigest()}
    return result

def verify(root,expected):
    return inventory(root)==expected

if __name__=="__main__":
    with tempfile.TemporaryDirectory() as td:
        root=Path(td)
        origin=root/"synthetic";origin.mkdir()
        (origin/"sample.txt").write_text("fictional content",encoding="utf-8")
        expected=inventory(origin)
        restored=root/"restored"
        shutil.copytree(origin,restored)
        if not verify(restored,expected): raise SystemExit("FAIL")
        print("PASS: synthetic restoration verified")
