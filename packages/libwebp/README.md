Source: libwebp
Applies-To: excalibur
Kind: bootstrap
Status: restored 2026-12-22 (full build with gif2webp and vwebp)

# libwebp

## T2 trim (2026-11-24): the gif2webp and vwebp tools

**Bootstrap only (decisions 16 and 24).** Yohane builds libwebp without the gif2webp and vwebp tools, because vwebp pulls in GLUT, Mesa and X. Found with
`tools/builddeps` and the min-cut analysis of 2026-11-24: T2 went from 833 sources to 269 with this batch.

**How:** `drop-build-deps` lists `libgif-dev`, `libglut-dev`; `tools/buildone` removes them from `debian/control` with `tools/trimcontrol`. The binary packages that need them may then fail to build; if so, a patch under `patches/` drops them from `debian/control` too, and this section says which.

**Restore** in the full pass, or when a package Yohane ships needs it: remove those names from `drop-build-deps`.

## Restored (2026-12-22)

Removed `drop-build-deps` now that giflib and freeglut are in the archive; kept in `+1` series at `revision` 2 (`keep-plus1`, decision 43).
