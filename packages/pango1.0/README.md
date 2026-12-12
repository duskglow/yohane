Source: pango1.0
Applies-To: 1.56.3-1
Kind: build-fix
Status: 0001 active

# pango1.0

The text layout library. Yohane builds it in batch 5 (printing and the graphics base, 2026-12-12); GTK, librsvg,
graphviz and cups-filters need it.

## 0001: `python3-docutils` is a build dependency under `nodoc` too

**Problem.** Every Yohane build uses the `nodoc` profile (decision 15). pango's `debian/rules` turns on
`-Dman-pages=true` whenever `pango1.0-tools` is built, and the man pages need `rst2man` from `python3-docutils`.
That build dependency is marked `<!nodoc>`, so it isn't installed, and meson stops while configuring:

```
../docs/meson.build:221:10: ERROR: Program 'rst2man rst2man.py' not found or not executable
```

**Change.** `0001-control-docutils-under-nodoc.patch` drops the `<!nodoc>` restriction from `python3-docutils`.
The man pages build as in Debian, and the packages are the same as Debian's.

**Version.** Patched, so `1.56.3-1+1yohane1` (decision 41). Checked with `dpkg --compare-versions`: above `1.56.3-1`
and any `+0yohaneN`, below `1.56.3-2`, `1.56.3-1.1` and `1.56.3-1+deb13u1`.
