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
