# zeroc-ice

## Dropped build dependency (`locales-all`)

`zeroc-ice` build-depends on `locales-all` (glibc's precompiled locale archive,
not provided by libniji). Dropping `locales-all` via `drop-build-deps` allows
`zeroc-ice` to build cleanly without source patches; `indep-root: stage4` keeps
`zeroc-ice-slice` version-aligned.
