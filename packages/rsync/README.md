Source: rsync
Applies-To: excalibur
Kind: release (decision 30)
Status: drop-build-deps active

# rsync

Added for alpha 1 (2026-11-30). rsync build-depends on `python3-cmarkgfm` to render its manual pages from Markdown.
The release tarball already ships the rendered pages (`rsync.1`, `rrsync.1`, `rsync-ssl.1`, `rsyncd.conf.5`), so
`drop-build-deps` removes the dependency and the shipped pages are installed as they are.
