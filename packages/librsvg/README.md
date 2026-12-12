Source: librsvg
Applies-To: 2.60.0+dfsg-1+deb13u1
Kind: build-fix
Status: 0001 active

# librsvg

The SVG rendering library. Yohane builds it in batch 5 (printing and the graphics base, 2026-12-12); graphviz,
cups-filters and chafa need it.

## 0001: `python3-docutils` is a build dependency under `nodoc` too

**Problem.** The same as pango1.0's 0001. Every Yohane build uses the `nodoc` profile (decision 15). librsvg
configures with `-Dauto_features=enabled`, which turns on the `rsvg-convert` man page, and `librsvg2-bin` installs
it. The man page needs `rst2man` from `python3-docutils`, but that build dependency is marked `<!nodoc>`, so meson
stops while configuring:

```
../meson.build:122:17: ERROR: Program 'rst2man rst2man.py' not found or not executable
```

**Change.** `0001-control-docutils-under-nodoc.patch` drops the `<!nodoc>` restriction from `python3-docutils`.
The man page builds as in Debian, and the packages are the same as Debian's.

**Version.** Patched, so `2.60.0+dfsg-1+deb13u1+1yohane1` (decision 41). Checked with `dpkg --compare-versions`:
above `2.60.0+dfsg-1+deb13u1` and any `+0yohaneN`, below `+deb13u2`, `+deb13u1.1` and `2.60.0+dfsg-2`.
