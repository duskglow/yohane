Source: libtomcrypt
Applies-To: 1.18.2+dfsg-7+deb13u1
Kind: build-fix
Status: active

# libtomcrypt

## Honour nodoc for PDF manual (2026-12-21)

libtomcrypt's `override_dh_auto_build` unconditionally runs `$(MAKE) V=1 docs` to build `doc/crypt.pdf` using
TeX Live (`texlive-latex-base`, `texlive-latex-recommended`, `texlive-latex-extra`), even when building with the
`nodoc` build option. Yohane builds with `nodoc` and does not build TeX Live yet.

`drop-build-deps` removes the three TeX Live build dependencies, and `patches/0001-honour-nodoc.patch` skips
`$(MAKE) V=1 docs` when `nodoc` is set in `DEB_BUILD_OPTIONS`. The shared and static crypto libraries, headers,
pkg-config metadata, manpage, and unit tests build unchanged.

**Restore** once TeX Live is built: remove `drop-build-deps` and the patch, and keep the source in the `+1` series
with `keep-plus1` and `revision` 2 (decision 43).

## Restored (2026-12-24)

With TeX Live built, `drop-build-deps` and `0001-honour-nodoc.patch` are removed; `keep-plus1`
and `revision` 2 keep the version above `+1yohane1` (decision 43).
