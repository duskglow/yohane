# snapper

## Dropped build dependency (`locales-all`)

`snapper` build-depends on `locales-all` for its locale test suite. `locales-all`
comes from glibc and is not provided by libniji. Dropping `locales-all` via
`drop-build-deps` allows `snapper` to build cleanly without source patches.
