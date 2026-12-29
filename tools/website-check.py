#!/usr/bin/python3
"""website-check.py [WEBSITEDIR] [--live [URL]]: sanity-check the Yohane Linux static website.

Checks run before deploy (and in CI):
  - Required assets and wrangler.jsonc integrity
  - UTF-8 encoding, LF line endings, basic HTML structure & required chrome (topbar, footer, title)
  - Zero broken local href/src links, missing images/stylesheets, or broken #anchors (intra- and cross-page)
  - Release notes archive consistency (<= 5 entries on notes.html, notes/.order matches notes/*.html)
  - Consistency between index.html stats and the newest release in notes.html (binary/source counts, libniji version)
  - Public hygiene (no private IPs, *.internal domains, or local home paths)

With --live [URL] (default https://yohanelinux.com), also probes the deployed site over HTTP(S) to confirm
200 OK responses, expected content types, and that the live homepage matches the local commit's archive counts.
"""
import glob
import json
import os
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser


REQUIRED_FILES = [
    "index.html",
    "install.html",
    "notes.html",
    "style.css",
    "mascot.webp",
]

REQUIRED_TAGS = {"html", "head", "body", "main", "header", "footer", "nav"}

HYGIENE_RE = re.compile(
    r"(?:/home/[a-zA-Z0-9._-]+|\b[a-z0-9-]+\.(?:mgmt|lan)\.internal\b|\b(?:10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3})\b)"
)


class PageInspector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.tags_seen = set()
        self.has_title = False
        self.has_viewport = False
        self.has_stylesheet = False
        self.has_topbar = False
        self.in_title = False
        self.title_text = ""

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        self.tags_seen.add(tag)
        if "id" in d and d["id"]:
            self.ids.add(d["id"])
        for attr in ("href", "src"):
            if attr in d and d[attr]:
                self.links.append((tag, attr, d[attr]))
        if tag == "title":
            self.in_title = True
        elif tag == "meta" and d.get("name") == "viewport":
            self.has_viewport = True
        elif tag == "link" and d.get("rel") == "stylesheet":
            self.has_stylesheet = True
        elif tag == "nav" and "topbar" in d.get("class", "").split():
            self.has_topbar = True

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
            if self.title_text.strip():
                self.has_title = True

    def handle_data(self, data):
        if self.in_title:
            self.title_text += data


def check_local(site_dir):
    errors = []
    warnings = []

    # 1. Required files
    for rel in REQUIRED_FILES:
        p = os.path.join(site_dir, rel)
        if not os.path.isfile(p) or os.path.getsize(p) == 0:
            errors.append(f"missing or empty required file: {p}")

    # 2. wrangler.jsonc check (if repo root has it)
    repo_root = os.path.dirname(os.path.abspath(site_dir))
    wrangler = os.path.join(repo_root, "wrangler.jsonc")
    if os.path.isfile(wrangler):
        try:
            raw = open(wrangler, encoding="utf-8").read()
            # Strip // line comments for JSONC parsing
            cleaned = re.sub(r"(?m)^\s*//.*$", "", raw)
            cfg = json.loads(cleaned)
            assets_dir = cfg.get("assets", {}).get("directory", "")
            if os.path.normpath(assets_dir) != os.path.normpath(os.path.basename(os.path.abspath(site_dir))):
                errors.append(f"wrangler.jsonc assets.directory={assets_dir!r} does not match {site_dir!r}")
        except Exception as exc:
            errors.append(f"invalid wrangler.jsonc: {exc}")

    # 3. Parse all HTML files
    html_files = sorted(
        [os.path.join(site_dir, f) for f in ("index.html", "install.html", "notes.html") if os.path.isfile(os.path.join(site_dir, f))]
        + sorted(glob.glob(os.path.join(site_dir, "notes", "*.html")))
    )
    parsed = {}
    raw_texts = {}

    for f in html_files:
        raw_bytes = open(f, "rb").read()
        if b"\r\n" in raw_bytes:
            errors.append(f"{f}: contains CRLF line endings (use LF)")
        try:
            text = raw_bytes.decode("utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"{f}: invalid UTF-8: {exc}")
            continue
        raw_texts[f] = text

        if not text.lstrip().lower().startswith("<!doctype html>"):
            errors.append(f"{f}: missing <!doctype html>")

        insp = PageInspector()
        insp.feed(text)
        insp.close()
        parsed[f] = insp

        missing_tags = REQUIRED_TAGS - insp.tags_seen
        if missing_tags:
            errors.append(f"{f}: missing required tags {sorted(missing_tags)}")
        if not insp.has_title:
            errors.append(f"{f}: missing non-empty <title>")
        if not insp.has_viewport:
            errors.append(f"{f}: missing <meta name='viewport'>")
        if not insp.has_stylesheet:
            errors.append(f"{f}: missing stylesheet link")
        if not insp.has_topbar:
            errors.append(f"{f}: missing shared <nav class='topbar'>")

        # Public hygiene check
        for m in HYGIENE_RE.finditer(text):
            errors.append(f"{f}: hygiene violation matched {m.group(0)!r}")

    # Check style.css hygiene & LF too
    css_path = os.path.join(site_dir, "style.css")
    if os.path.isfile(css_path):
        css_bytes = open(css_path, "rb").read()
        if b"\r\n" in css_bytes:
            errors.append(f"{css_path}: contains CRLF line endings (use LF)")

    # 4. Link and anchor validation
    for f, insp in parsed.items():
        fdir = os.path.dirname(f)
        for tag, attr, val in insp.links:
            if val.startswith(("http://", "https://", "mailto:", "data:")):
                continue
            if val.startswith("#"):
                if val[1:] not in insp.ids:
                    errors.append(f"{f}: broken anchor {val}")
                continue
            path_part, _, frag = val.partition("#")
            if path_part in ("./", "../"):
                target = os.path.normpath(os.path.join(fdir, path_part, "index.html"))
            else:
                target = os.path.normpath(os.path.join(fdir, path_part))
            if not os.path.exists(target):
                errors.append(f"{f}: broken local {attr}={val!r} (missing {target})")
            elif frag and target in parsed and frag not in parsed[target].ids:
                errors.append(f"{f}: broken cross-page anchor {val!r} (no id={frag!r} in {target})")

    # 5. Notes archive consistency
    notes_html = os.path.join(site_dir, "notes.html")
    order_file = os.path.join(site_dir, "notes", ".order")
    if notes_html in raw_texts:
        ntext = raw_texts[notes_html]
        release_ids = re.findall(r'<section id="([^"]+)" class="release">', ntext)
        if not release_ids:
            errors.append("notes.html: no <section class='release'> entries found")
        elif len(release_ids) > 5:
            errors.append(f"notes.html: has {len(release_ids)} release sections (expected <= 5; run tools/notes-archive.py)")
        if os.path.isfile(order_file):
            ordered = open(order_file, encoding="utf-8").read().split()
            for sid in ordered:
                ap = os.path.join(site_dir, "notes", f"{sid}.html")
                if not os.path.isfile(ap):
                    errors.append(f"notes/.order lists {sid!r} but {ap} is missing")
                if sid in release_ids:
                    errors.append(f"{sid!r} appears in both notes.html and notes/.order")
            on_disk = {os.path.basename(p)[:-5] for p in glob.glob(os.path.join(site_dir, "notes", "*.html"))}
            unlisted = sorted(on_disk - set(ordered))
            if unlisted:
                errors.append(f"archived notes not listed in notes/.order: {unlisted}")

    # 6. Cross-page stat consistency (index.html vs newest release in notes.html)
    index_html = os.path.join(site_dir, "index.html")
    if index_html in raw_texts and notes_html in raw_texts:
        idx_text = raw_texts[index_html]
        # Extract newest section of notes.html
        m_first = re.search(r'<section id="[^"]+" class="release">.*?</section>', raw_texts[notes_html], re.S)
        if m_first:
            first_sec = m_first.group(0)
            m_counts = re.search(r'([\d,]+)\s+binaries\s+across\s+([\d,]+)\s+sources', first_sec)
            if m_counts:
                bins_s, srcs_s = m_counts.group(1), m_counts.group(2)
                if bins_s not in idx_text:
                    errors.append(f"index.html missing latest binary count {bins_s} from top release note")
                if srcs_s not in idx_text:
                    errors.append(f"index.html missing latest source count {srcs_s} from top release note")
            m_niji = re.search(r'(2\.39\+niji\d{8}\.\d+-\d+)', first_sec)
            if m_niji and m_niji.group(1) not in idx_text:
                warnings.append(f"index.html does not mention latest libniji version {m_niji.group(1)} from top release note")

    return len(html_files), errors, warnings, raw_texts


def check_live(base_url, site_dir, raw_texts):
    errors = []
    base = base_url.rstrip("/")

    # Determine expected latest binary count from local index.html
    expected_token = None
    idx_path = os.path.join(site_dir, "index.html")
    if idx_path in raw_texts:
        m = re.search(r'<span class="num">([\d,]+)</span>', raw_texts[idx_path])
        if m:
            expected_token = m.group(1)

    probes = [
        ("/", "text/html", expected_token),
        ("/install.html", "text/html", "yohane-0-alpha4.1"),
        ("/notes.html", "text/html", "Release notes"),
        ("/style.css", "text/css", "--accent"),
        ("/mascot.webp", "image/webp", None),
        ("/shots/alpha3.1-desktop.webp", "image/webp", None),
        ("/notes/alpha4.1.html", "text/html", "Alpha 4.1"),
    ]

    for path, want_ct, want_str in probes:
        url = base + path
        req = urllib.request.Request(url, headers={"User-Agent": "yohane-website-check/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                status = resp.status
                ct = resp.headers.get("Content-Type", "")
                body = resp.read()
                if status != 200:
                    errors.append(f"LIVE {url}: HTTP {status}")
                    continue
                if not body:
                    errors.append(f"LIVE {url}: empty body")
                    continue
                if want_ct and want_ct not in ct.lower():
                    errors.append(f"LIVE {url}: unexpected Content-Type {ct!r} (expected {want_ct!r})")
                if want_str and want_str.encode("utf-8") not in body:
                    errors.append(f"LIVE {url}: missing expected text {want_str!r}")
        except urllib.error.HTTPError as exc:
            errors.append(f"LIVE {url}: HTTP {exc.code} {exc.reason}")
        except Exception as exc:
            errors.append(f"LIVE {url}: request failed: {exc}")

    return len(probes), errors


def main():
    args = sys.argv[1:]
    live_url = None
    if "--live" in args:
        i = args.index("--live")
        if i + 1 < len(args) and not args[i + 1].startswith("-"):
            live_url = args[i + 1]
            del args[i : i + 2]
        else:
            live_url = "https://yohanelinux.com"
            del args[i : i + 1]

    site_dir = args[0] if args else "website"
    n_html, errors, warnings, raw_texts = check_local(site_dir)

    for w in warnings:
        print(f"WARN: {w}", file=sys.stderr)

    if live_url:
        n_probes, live_errors = check_live(live_url, site_dir, raw_texts)
        errors.extend(live_errors)
        live_summary = f", {n_probes} live probes against {live_url}"
    else:
        live_summary = ""

    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        print(f"website-check: FAILED ({len(errors)} error(s) across {n_html} HTML files{live_summary})", file=sys.stderr)
        sys.exit(1)

    print(f"website-check: OK ({n_html} HTML files, 0 errors{live_summary})")


if __name__ == "__main__":
    main()
