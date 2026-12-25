Source: libmoose-perl
Applies-To: 2.2207-1
Kind: bootstrap
Status: active

# libmoose-perl

Test-only dependencies (`libdatetime-format-mysql-perl`, `libdbm-deep-perl`, etc.) are marked `<!nocheck>` in `debian/control`.
`build-profiles` sets `nocheck` so `libmoose-perl` builds without pulling the optional test-suite dependency tree.
