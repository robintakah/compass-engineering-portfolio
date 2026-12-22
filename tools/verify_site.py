"""Offline structural checks for the independently authored portfolio website."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import xml.etree.ElementTree as ET
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "docs"
ASSETS = {"product.svg", "layers.svg", "data-flow.svg", "delivery.svg", "recovery.svg"}
ALLOWED_HOSTS = {"github.com", "www.linkedin.com", "robintakah.github.io"}

def check(condition, message):
    if not condition:
        raise ValueError(message)

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.links, self.images = set(), [], []
        self.h1 = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        check(tag not in {"script", "iframe", "object", "embed", "form"}, f"Unexpected active element: {tag}")
        check(not any(k.startswith("on") for k in a), "Inline handler not allowed")
        if "id" in a:
            check(a["id"] not in self.ids, "Duplicate ID: " + a["id"])
            self.ids.add(a["id"])
        if tag == "h1":
            self.h1 += 1
        if tag == "img":
            check(bool(a.get("alt")), "Image needs alternative text")
            self.images.append(a["src"])
        for k in ("href", "src"):
            if k in a:
                self.links.append(a[k])

def validate():
    check((SITE / ".nojekyll").is_file(), "Missing .nojekyll")
    page = Page()
    page.feed((SITE / "index.html").read_text(encoding="utf-8"))
    check(page.h1 == 1, "Expected one H1")
    check({"architecture", "case-studies", "demos", "verification", "contact"} <= page.ids, "Missing navigation section")
    for url in page.links:
        u = urlsplit(url)
        if u.scheme or u.netloc:
            check(u.scheme == "https" and u.netloc in ALLOWED_HOSTS, "Unexpected external target: " + url)
        elif u.path:
            path = (SITE / unquote(u.path)).resolve()
            check(path.is_relative_to(SITE.resolve()) and path.is_file(), "Invalid local link: " + url)
        elif u.fragment:
            check(u.fragment in page.ids, "Broken anchor: " + url)
    ns = "{http://www.w3.org/2000/svg}"
    for name in ASSETS:
        check("assets/" + name in page.images, "Diagram not visible: " + name)
        svg = ET.parse(SITE / "assets" / name).getroot()
        check(svg.tag == ns + "svg" and svg.find(ns + "title") is not None and svg.find(ns + "desc") is not None, "Diagram missing accessible metadata")
        for element in svg.iter():
            check(element.tag not in {ns+"script",ns+"foreignObject"}, "Unexpected SVG active content")
            check(not any(key.startswith("on") for key in element.attrib), "SVG inline handler")
    png = SITE / "assets" / "demo-dashboard.png"
    check(png.exists() == ("assets/demo-dashboard.png" in page.images), "Screenshot link mismatch")
    if png.exists():
        data = png.read_bytes()
        check(len(data) > 10000 and data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR", "Invalid screenshot")
        w,h = struct.unpack(">II", data[16:24])
        check(960 <= w <= 2500 and 460 <= h <= 2000, "Unexpected screenshot dimensions")
    for p in (SITE / "assets").iterdir():
        check(p.name in ASSETS or p.name == "demo-dashboard.png", "Unexpected website asset: " + p.name)
    print("PASS: website navigation, local links, image accessibility, five SVG diagrams and optional PNG structure")
    print("NOTE: structural validation is not browser, accessibility-conformance or remote-link testing.")

if __name__ == "__main__":
    try:
        validate()
    except (ValueError, OSError, ET.ParseError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
