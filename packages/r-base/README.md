Source: r-base
Applies-To: 4.5.0-3
Kind: build-fix
Status: active

# r-base

## Honour nodoc for doc/NEWS*.rds (2026-12-24)

Under `nodoc`, `debian/rules` skips `$(MAKE) docs`, leaving `doc/NEWS.rds`, `doc/NEWS.2.rds`,
and `doc/NEWS.3.rds` unbuilt even though `make install` unconditionally installs them.
`patches/0001-nodoc-news-rds.patch` builds those three `.rds` files in the `else` branch.
`indep-root: stage4` builds the matching `arch: all` packages (`r-base`, `r-recommended`, etc.).
