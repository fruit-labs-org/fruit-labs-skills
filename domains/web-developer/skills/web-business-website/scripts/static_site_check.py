#!/usr/bin/env python3
"""Static pre-deploy check for a built site folder (read-only).

Usage:
    python3 static_site_check.py /path/to/build-output   # e.g. out/, dist/, build/

Checks every .html file for the basics an agent must not ship without:
  - <html lang>, <title> (10-60 chars), meta description (50-160 chars)
  - meta viewport, exactly one <h1>, canonical link, og:title / og:image
  - <img> without alt, <img> without width/height (CLS risk)
  - internal links/assets that point to files missing from the build
  - http:// (mixed-content) asset URLs
Exit code 0 = no errors (warnings allowed), 1 = errors found, 2 = bad usage.
It never writes, deletes or downloads anything.
"""
import os
import sys
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.title = ""
        self._in_title = False
        self.meta = {}
        self.h1 = 0
        self.canonical = False
        self.imgs = []
        self.refs = []

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title":
            self._in_title = True
        elif tag == "meta":
            key = a.get("name") or a.get("property")
            if key:
                self.meta[key.lower()] = a.get("content", "")
        elif tag == "h1":
            self.h1 += 1
        elif tag == "link":
            rel = a.get("rel", "").lower()
            if "canonical" in rel:
                self.canonical = True
            if a.get("href") and ("stylesheet" in rel or "icon" in rel):
                self.refs.append(a["href"])
        elif tag == "img":
            self.imgs.append(a)
            if a.get("src"):
                self.refs.append(a["src"])
        elif tag == "a" and a.get("href"):
            self.refs.append(a["href"])
        elif tag == "script" and a.get("src"):
            self.refs.append(a["src"])

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def resolve(root, page_dir, ref):
    """Return the local file a same-site ref should map to, or None if external."""
    u = urlparse(ref)
    if u.scheme or u.netloc or ref.startswith(("#", "mailto:", "tel:", "data:", "javascript:")):
        return None
    path = unquote(u.path)
    if not path:
        return None
    base = root if path.startswith("/") else page_dir
    target = os.path.normpath(os.path.join(base, path.lstrip("/")))
    candidates = [target, target + ".html", os.path.join(target, "index.html")]
    return candidates


def check_page(root, file_path):
    errors, warns = [], []
    with open(file_path, encoding="utf-8", errors="replace") as fh:
        html = fh.read()
    p = PageParser()
    p.feed(html)
    t = p.title.strip()
    if not p.lang:
        errors.append("missing <html lang>")
    if not t:
        errors.append("missing <title>")
    elif not 10 <= len(t) <= 60:
        warns.append(f"title length {len(t)} (aim 10-60)")
    desc = p.meta.get("description", "")
    if not desc:
        errors.append("missing meta description")
    elif not 50 <= len(desc) <= 160:
        warns.append(f"meta description length {len(desc)} (aim 50-160)")
    if "viewport" not in p.meta:
        errors.append("missing meta viewport (mobile-first)")
    if p.h1 != 1:
        warns.append(f"{p.h1} <h1> elements (want exactly 1)")
    if not p.canonical:
        warns.append("no canonical link")
    for key in ("og:title", "og:image"):
        if key not in p.meta:
            warns.append(f"missing {key}")
    for img in p.imgs:
        src = img.get("src", "?")
        if "alt" not in img:
            errors.append(f"img without alt: {src}")
        if not (img.get("width") and img.get("height")):
            warns.append(f"img without width/height (CLS risk): {src}")
    page_dir = os.path.dirname(file_path)
    for ref in p.refs:
        if ref.startswith("http://"):
            warns.append(f"insecure http:// URL: {ref}")
        cands = resolve(root, page_dir, ref)
        if cands and not any(os.path.exists(c) for c in cands):
            errors.append(f"broken internal ref: {ref}")
    return errors, warns


def main():
    if len(sys.argv) != 2 or not os.path.isdir(sys.argv[1]):
        print(__doc__)
        return 2
    root = os.path.abspath(sys.argv[1])
    pages = []
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in ("node_modules", ".git")]
        pages += [os.path.join(dp, f) for f in fn if f.endswith(".html")]
    if not pages:
        print(f"No .html files under {root}. Build first (next build with output: 'export', astro build).")
        return 2
    total_err = total_warn = 0
    for page in sorted(pages):
        errs, warns = check_page(root, page)
        rel = os.path.relpath(page, root)
        if errs or warns:
            print(f"\n{rel}")
            for e in errs:
                print(f"  ERROR {e}")
            for w in warns:
                print(f"  warn  {w}")
        total_err += len(errs)
        total_warn += len(warns)
    print(f"\nChecked {len(pages)} page(s): {total_err} error(s), {total_warn} warning(s).")
    return 1 if total_err else 0


if __name__ == "__main__":
    sys.exit(main())
