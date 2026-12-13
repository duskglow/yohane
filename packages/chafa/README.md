Source: chafa
Applies-To: 1.14.5-1
Kind: bootstrap
Status: restored 2026-12-13 (was: active)

# chafa

Image-to-text converter. Yohane builds it in batch 5 (printing and the graphics base, 2026-12-12) because harfbuzz
build-depends on `libchafa-dev` (its `hb-view` tool can draw to a terminal).

**The loop.** harfbuzz needs chafa; chafa needs `librsvg2-dev` and `libavif-dev`; librsvg needs harfbuzz (through
pango too), and libavif needs aom, which is held for libniji#32. Debian never meets this loop because its archive
already has all of them.

**How it's broken.** `drop-build-deps` removes `librsvg2-dev` and `libavif-dev`. chafa's configure script detects
both optionally, so the build simply leaves out the SVG and AVIF loaders of the `chafa` command-line tool. The
loaders live only in the tool: the `libchafa` library that harfbuzz links against is the same either way. So
harfbuzz, pango and librsvg build normally on this chafa.

**Restore** once librsvg and libavif are built: remove `drop-build-deps` and rebuild chafa so the tool can show SVG
and AVIF images again. Versioning: this build is `1.14.5-1+1yohane1`, and an unpatched rebuild
(`1.14.5-1+0yohaneN`) would sort *below* it, so the restore needs a version that sorts above `1.14.5-1+1yohane1`.
Check it with `dpkg --compare-versions` and bring the scheme to the owner before building.

## Restored (2026-12-13)

The build dependencies dropped in the bootstrap (`librsvg2-dev`, `libavif-dev`) are in Yohane's archive now, so `drop-build-deps` is removed and the package builds as in Debian again. That brings back the `chafa` tool's SVG and AVIF image loaders.

**Version.** It shipped as `1.14.5-1+1yohane1`, and a plain rebuild of the same Debian version (`+0yohane1`) would sort below that. Under decision 43 a version only means "a newer release", so `keep-plus1` keeps it in the `+1` series: `1.14.5-1+1yohane2` (`revision` 2), checked with `dpkg --compare-versions`. The next Debian revision starts again at `+0yohane1`.
