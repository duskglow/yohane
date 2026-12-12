Source: libexif
Applies-To: 0.6.25-1+deb13u1
Kind: build-fix
Status: active (permanent)

# libexif

The EXIF metadata library. Yohane builds it in batch 5 (printing and the graphics base, 2026-12-12) for
cups-filters.

## drop-build-deps: `graphviz`

**Problem.** libexif build-depends on `graphviz` (and `doxygen`) for its API documentation. Yohane's graphviz needs
GTK 2, and GTK 2 can't be installed until GTK 4 (`gtk-update-icon-cache`) and mesa are built, which wait on a libniji
fix. That would hold libexif, and with it cups-filters and printing.

**Why it can go.** libexif's `configure` treats graphviz's `dot` as optional; doxygen only draws diagrams with it. The
doxygen HTML goes only into `libexif-doc` (`Architecture: all`), which Yohane imports rather than builds.
`libexif12` and `libexif-dev` are the same.

**Version.** Patched, so `0.6.25-1+deb13u1+1yohane1` (decision 41). Checked with `dpkg --compare-versions`: above
`0.6.25-1+deb13u1` and any `+0yohaneN`, below `+deb13u2`, `+deb13u1.1` and `0.6.25-2`.

**Permanent.** The built packages don't depend on it, so there's nothing to restore. Removing this file later would
make an unpatched `+0yohaneN` build, which sorts below this one. Leave it in place until the next Debian revision.
