# snapper

## Dropped build dependency (`locales-all`)

`snapper` build-depends on `locales-all` for its locale test suite. `locales-all`
comes from glibc and is not provided by libniji. Dropping `locales-all` via
`drop-build-deps` allows `snapper` to build cleanly.

The temporary C++11 `_ISOC11_SOURCE` patch was dropped after
`libniji snapshot-2026-12-29.2` fixed
https://github.com/duskglow/libniji/issues/59; `keep-plus1` and `revision`
(`2`) preserve monotonic upgrade ordering over `0.10.6-1.2+1yohane1` until
upstream advances past `0.10.6-1.2`.
