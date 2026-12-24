Source: libdc1394
Applies-To: 2.2.6-5
Kind: build-fix
Status: active

# libdc1394

## Honour nodoc (2026-12-17)

debian/rules always builds the Doxygen HTML and PDF manuals, which need doxygen-latex and TeX Live. Yohane builds with
`nodoc`, so `patches/0001-honour-nodoc.patch` configures `--disable-doxygen-doc` and skips the `doxygen-pdf` target
under nodoc, and marks `libdc1394-doc` `<!nodoc>`. `drop-build-deps` removes `doxygen-latex`,
`texlive-fonts-recommended` and `texlive-latex-recommended`. The library and `libdc1394-utils` are unchanged. Part of the
media batch (GStreamer's IIDC camera plugin). The version is `2.2.6-5+1yohane1` (decision 41).

**Restore** when documentation is built again (see the GHC/nodoc milestone): remove the patch and `drop-build-deps`.

## Restored (2026-12-24)

With TeX Live and `doxygen-latex` available, `drop-build-deps` and `0001-honour-nodoc.patch`
are removed; `keep-plus1`, `revision` 2, and `indep-root: stage4` restore the full unpatched build
at `2.2.6-5+1yohane2`.
