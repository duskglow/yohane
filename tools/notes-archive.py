#!/usr/bin/python3
"""notes-archive.py WEBSITEDIR [--keep N]: keep the N newest release sections (default 5) on notes.html and move each
older one to its own page, notes/<id>.html. Run it after adding a section; it is idempotent.

- notes.html's contents list keeps every release: anchors for the sections still on the page, links to
  notes/<id>.html for archived ones.
- Each archived page has the site's header and footer, a link back to the current notes and the full contents list.
- href="#id" links inside sections, and notes.html#id links in the site's other pages, are rewritten to wherever
  the target section now lives.
- Old links to notes.html#<archived id> still work: a small inline script on notes.html sends them on.
"""
import sys, os, re, html

args = sys.argv[1:]
keep = 5
if "--keep" in args:
    i = args.index("--keep"); keep = int(args[i + 1]); del args[i:i + 2]
site = args[0]
nf = os.path.join(site, "notes.html")
adir = os.path.join(site, "notes")
text = open(nf, encoding="utf-8").read()

# --- split notes.html ---------------------------------------------------------------------------------------------
m_main = re.search(r'<main class="wrap">\n', text)
m_end = text.index("</main>")
head, body, tail = text[:m_main.end()], text[m_main.end():m_end], text[m_end:]
sec_re = re.compile(r'  <section id="([^"]+)" class="release">.*?\n  </section>\n', re.S)
sections = [(m.group(1), m.group(0)) for m in sec_re.finditer(body)]
leftover = sec_re.sub("", body)
assert leftover.strip() == "", "notes.html <main> holds something besides release sections"

toc_re = re.compile(r'(    <nav class="toc">\n)(.*?)(    </nav>\n)', re.S)
m_toc = toc_re.search(head)
toc_items = re.findall(r'      <a href="([^"]+)">(.*?)</a>\n', m_toc.group(2))

def tid(href):
    """the section id a contents-list href points to"""
    if href.startswith("#"):
        return href[1:]
    m = re.fullmatch(r"notes/([^/]+)\.html", href)
    return m.group(1) if m else None

order = [tid(h) for h, _ in toc_items]
labels = {tid(h): lbl for h, lbl in toc_items}
on_page = [sid for sid, _ in sections]
assert on_page == [s for s in order if s in on_page], "contents list and sections are in different orders"
already = [s for s in order if s not in on_page]
for s in already:
    assert os.path.exists(os.path.join(adir, s + ".html")), f"contents lists {s}, but it is neither on the page nor archived"

stay = on_page[:keep]
move = on_page[keep:]
archived = set(already) | set(move)

def link_main(sid):          # href for section sid, from notes.html
    return f"notes/{sid}.html" if sid in archived else f"#{sid}"
def link_arch(sid, here):    # href for section sid, from notes/<here>.html
    if sid == here:
        return f"#{sid}"
    return f"{sid}.html" if sid in archived else f"../notes.html#{sid}"

known = set(order)
def rewrite(s, fn):
    return re.sub(r'href="#([^"]+)"', lambda m: f'href="{fn(m.group(1))}"' if m.group(1) in known else m.group(0), s)

def up_one(s):
    """relative links in a section moved into notes/ point one directory up (install.html -> ../install.html)"""
    return re.sub(r'(href|src)="(?![#/]|[a-z][a-z0-9+.-]*:)([^"]+)"', r'\1="../\2"', s)

def toc(fn):
    return "".join(f'      <a href="{fn(s)}">{labels[s]}</a>\n' for s in order)

# --- archived pages -----------------------------------------------------------------------------------------------
foot = tail[tail.index("<footer>"):]
os.makedirs(adir, exist_ok=True)
for sid, sec in sections:
    if sid not in move:
        continue
    h2 = re.search(r"<h2>(.*?)</h2>", sec, re.S).group(1)
    title = html.unescape(re.sub(r"<[^>]+>", "", h2)).strip()
    page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Yohane Linux release notes: {html.escape(title)}</title>
<meta name="description" content="Archived Yohane Linux release notes: {html.escape(title)}.">
<link rel="icon" href="../mascot.webp" type="image/webp">
<link rel="stylesheet" href="../style.css">
</head>
<body>

<header class="pagehead">
  <div class="wrap">
    <a class="home" href="../"><img src="../mascot.webp" width="1493" height="1999" alt=""> Yohane Linux</a>
    <h1>Release notes</h1>
    <p class="tagline">An archived entry. The newest releases are in the <a href="../notes.html">current release notes</a>.</p>
    <nav class="toc">
{toc(lambda s: link_arch(s, sid))}    </nav>
  </div>
</header>

<main class="wrap">
{rewrite(up_one(sec), lambda s: link_arch(s, sid))}
</main>

{foot}'''
    out = os.path.join(adir, sid + ".html")
    open(out + ".new", "w", encoding="utf-8").write(page)
    os.replace(out + ".new", out)

# --- notes.html ---------------------------------------------------------------------------------------------------
redirect = ('<script>(function(){var a=' + str(sorted(archived)).replace("'", '"').replace(" ", "")
            + ';var h=location.hash.slice(1);if(a.indexOf(h)>=0)location.replace("notes/"+h+".html");})();</script>\n')
head = re.sub(r'<script>\(function\(\)\{var a=.*?</script>\n', "", head)
if archived:
    head = head.replace("</head>\n", redirect + "</head>\n", 1)
head = toc_re.sub(lambda m: m.group(1) + toc(link_main) + m.group(3), head)
new_body = "".join(rewrite(sec, link_main) + "\n" for sid, sec in sections if sid in stay)
new = head + new_body + tail
open(nf + ".new", "w", encoding="utf-8").write(new)
os.replace(nf + ".new", nf)

# --- the site's other pages: notes.html#<archived> -> notes/<id>.html ---------------------------------------------
for fn in sorted(os.listdir(site)):
    if not fn.endswith(".html") or fn == "notes.html":
        continue
    p = os.path.join(site, fn)
    t = open(p, encoding="utf-8").read()
    t2 = re.sub(r'href="notes\.html#([^"]+)"', lambda m: f'href="notes/{m.group(1)}.html"' if m.group(1) in archived
                else m.group(0), t)
    if t2 != t:
        open(p + ".new", "w", encoding="utf-8").write(t2)
        os.replace(p + ".new", p)
        print("links updated:", fn)

print(f"notes.html: {len(stay)} sections; archived now: {len(move)}, before: {len(already)}")
