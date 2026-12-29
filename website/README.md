# Website

The Yohane Linux website: one static page, `index.html`, plus the mascot image `mascot.webp`.

There is no build step and nothing is loaded from other sites. To publish it, copy this directory's files to the
web server's document root. To preview it locally:

    python3 -m http.server --directory website 8000

and open <http://localhost:8000/>.

The page follows the reader's light or dark setting and works at phone width.

## The mascot

`mascot.webp` is Yohane Linux's mascot, a penguin idol. It is a transparent WebP (1493×1999), shown on the page at
up to 380 px wide.

## Release notes and their archive

`notes.html` holds the five newest release sections, with a contents list at the top, and ends with a table of the
older releases (date, release). Each older release has its own page in `notes/`, for example `notes/alpha1.html`,
which ends with the table of every release. `notes/.order` keeps the archived releases in order for the script.

After adding a section to `notes.html` (newest first, with its line in the contents list), run:

    python3 -I tools/notes-archive.py website

It moves any section past the fifth into `notes/`, rewrites links between sections (and `notes.html#...` links in the
other pages) to wherever their target now lives, and keeps old `notes.html#<id>` bookmarks working with a small inline
redirect. Running it again changes nothing. Publishing copies the `notes/` directory along with the other files.

## Sanity check & deploy verification

Before pushing to `main` (which deploys via Cloudflare Workers using `wrangler.jsonc`), run:

    python3 -I tools/website-check.py website

This validates required files, `wrangler.jsonc`, UTF-8/LF encoding, HTML structure, local links/assets/anchors,
`notes-archive.py` consistency, cross-page package count agreement between `index.html` and `notes.html`, and
public-repo hygiene. It also runs automatically via `.github/workflows/website-check.yml` on PRs and pushes to `main`.

After deploy, verify the live site with:

    python3 -I tools/website-check.py website --live https://yohanelinux.com
