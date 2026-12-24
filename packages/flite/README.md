Source: flite
Applies-To: 2.2-7
Kind: build-fix
Status: active

# flite

## Honour nodoc for PDF/HTML/info manual (2026-12-23)

`override_dh_auto_build` unconditionally builds `doc/flite.pdf`, `doc/flite.html`, and `doc/flite.info` using
`texlive`, even under `nodoc`. Yohane builds with `nodoc` and does not build TeX Live yet.

`drop-build-deps` removes `texlive`, and `patches/0001-honour-nodoc.patch` skips the `doc/` build when `nodoc` is
set in `DEB_BUILD_OPTIONS`. The speech synthesis libraries, headers, and `flite` binary build unchanged.

**Restore** once TeX Live is built: remove `drop-build-deps` and the patch, and keep the source in the `+1` series
with `keep-plus1` and `revision` 2 (decision 43).

## Restored (2026-12-24)

With TeX Live built, `drop-build-deps` and `0001-honour-nodoc.patch` are removed; `keep-plus1`
and `revision` 2 keep the version above `+1yohane1` (decision 43).
