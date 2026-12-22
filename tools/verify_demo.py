"""Offline structural checks for the hosted static synthetic example."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import re
ROOT=Path(__file__).resolve().parents[1]/"docs"
DEMO=ROOT/"demo"
def check(ok,msg):
    if not ok: raise ValueError(msg)
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=set();self.links=[];self.scripts=[];self.labels=[];self.csp=""
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        check(tag not in {"iframe","object","embed"},"Unexpected active element")
        check(not any(k.startswith("on") for k in a),"Inline handler prohibited")
        if "id" in a:
            check(a["id"] not in self.ids,"Duplicate ID");self.ids.add(a["id"])
        if tag=="script":
            check(a.get("type")=="module" and a.get("src")=="app.js","Unexpected script");self.scripts.append(a["src"])
        if tag=="label":self.labels.append(a.get("for"))
        if tag=="form":check("action" not in a,"Forms must not submit data to remote endpoint")
        if tag=="meta" and a.get("http-equiv")=="Content-Security-Policy":self.csp=a["content"]
        for k in ("href","src"):
            if k in a:self.links.append(a[k])
p=Page();p.feed((DEMO/"index.html").read_text(encoding="utf-8"))
check(p.scripts==["app.js"],"Missing module")
check({"query","category","sort","role","rows","page-info","previous","next","asset-id","asset-name","asset-category","create","message","total","matches","clear","reset","role-label","permission"}<=p.ids,"Missing required UI control")
check(all(label in p.ids for label in p.labels),"Missing form label target")
check("connect-src 'none'" in p.csp and "form-action 'none'" in p.csp and "script-src 'self'" in p.csp,"Missing network/active content restrictions")
for link in p.links:
    u=urlsplit(link)
    if u.scheme or u.netloc:check(u.scheme=="https" and u.netloc=="github.com","Unexpected remote link")
    elif u.path:
        dest=(DEMO/u.path).resolve();check(dest.is_relative_to(ROOT.resolve()) and dest.is_file(),"Broken local resource: "+link)
for fn in ("app.js","model.js"):
    data=(DEMO/fn).read_text(encoding="utf-8")
    check(not re.search(r"\b(fetch|XMLHttpRequest|WebSocket|localStorage|sessionStorage|innerHTML|eval)\s*(?:\(|\.|=)",data),"Unexpected network, storage or HTML injection primitive")
check('href="demo/index.html"' in (ROOT/"index.html").read_text(encoding="utf-8"),"Demo link missing from main site")
print("PASS: browser demo entry point, internal resources, controls, local-only CSP and no network/storage primitives")
print("NOTE: structural validation and model tests are not browser E2E, security certification or production identity tests.")
