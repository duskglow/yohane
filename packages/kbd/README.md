Source: kbd
Applies-To: excalibur
Kind: release (decision 30)
Status: drop-build-deps active

# kbd

Added for alpha 1 (2026-11-30). kbd build-depends on `linuxdoc-tools` for its SGML documentation, which the
bootstrap doesn't build (decision 15, nodoc). `drop-build-deps` removes it. The manual pages and the charset tables
in `docs/doc` are plain files and still installed.
