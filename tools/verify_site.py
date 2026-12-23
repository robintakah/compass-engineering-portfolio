"""Offline structural checks for the independently authored portfolio website."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import xml.etree.ElementTree as ET
import struct
import zlib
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

SOCIAL_BASE = "https://robintakah.github.io/compass-engineering-portfolio/"
SOCIAL_PREVIEWS = {
    "index.html": ("social-preview-portfolio.png", SOCIAL_BASE),
    "demo/index.html": ("social-preview-demo.png", SOCIAL_BASE + "demo/"),
}
SOCIAL_ASSETS = {filename for filename, _ in SOCIAL_PREVIEWS.values()}

class SocialMetadata(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_head = False
        self.tags = {}

    def handle_starttag(self, tag, attrs):
        if tag == "head":
            self.in_head = True
        a = dict(attrs)
        key = a.get("property", "")
        if tag == "meta" and key.startswith("og:"):
            check(self.in_head, "Social metadata must be in HTML head")
            check(key not in self.tags, "Duplicate Open Graph tag: " + key)
            self.tags[key] = a.get("content", "")

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False

def validate_social_png(path):
    check(path.is_file() and not path.is_symlink(), "Missing or unsafe social preview: " + path.name)
    data = path.read_bytes()
    check(10000 < len(data) < 1000000 and data[:8] == b"\x89PNG\r\n\x1a\n", "Invalid preview PNG: " + path.name)
    check(data[8:12] == struct.pack(">I", 13) and data[12:16] == b"IHDR", "Invalid preview PNG header")
    check(struct.unpack(">II", data[16:24]) == (1280, 640), "Unexpected social preview dimensions: " + path.name)
    pos, seen_idat, seen_end = 8, False, False
    while pos < len(data):
        check(pos + 12 <= len(data), "Truncated preview PNG chunk")
        size = struct.unpack(">I", data[pos:pos+4])[0]
        end = pos + 12 + size
        check(end <= len(data), "Invalid preview PNG chunk length")
        kind = data[pos+4:pos+8]
        checksum = struct.unpack(">I", data[end-4:end])[0]
        check(zlib.crc32(data[pos+4:end-4]) & 0xffffffff == checksum, "Invalid preview PNG chunk CRC")
        if kind == b"IDAT":
            seen_idat = True
        if kind == b"IEND":
            check(size == 0 and end == len(data), "Invalid PNG end or trailing data")
            seen_end = True
        pos = end
    check(seen_idat and seen_end, "Preview PNG missing image data or end chunk")

def validate_social_previews():
    required = {"og:type", "og:title", "og:description", "og:url", "og:image", "og:image:width", "og:image:height", "og:image:alt"}
    for name, (filename, url) in SOCIAL_PREVIEWS.items():
        parser = SocialMetadata()
        parser.feed((SITE / name).read_text(encoding="utf-8"))
        tags = parser.tags
        check(set(tags) == required and all(tags.values()), "Missing or unexpected social metadata: " + name)
        check(tags["og:type"] == "website" and tags["og:url"] == url, "Incorrect social URL or type: " + name)
        check(tags["og:image"] == SOCIAL_BASE + "assets/" + filename, "Incorrect social image URL: " + name)
        check(tags["og:image:width"] == "1280" and tags["og:image:height"] == "640", "Incorrect declared social image dimensions: " + name)
        validate_social_png(SITE / "assets" / filename)
    print("PASS: two exact social preview filenames, Open Graph URLs, dimensions and PNG chunk CRCs")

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
        check(p.name in ASSETS or p.name == "demo-dashboard.png" or p.name in SOCIAL_ASSETS, "Unexpected website asset: " + p.name)
    validate_social_previews()
    print("PASS: website navigation, local links, image accessibility, five SVG diagrams and optional PNG structure")
    print("NOTE: structural validation is not browser, accessibility-conformance or remote-link testing.")

if __name__ == "__main__":
    try:
        validate()
    except (ValueError, OSError, ET.ParseError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
