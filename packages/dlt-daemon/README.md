Source: dlt-daemon
Applies-To: 2.18.10-10
Kind: build-fix
Status: active

# dlt-daemon

## Honour nodoc for pandoc manpages (2026-12-24)

`dlt-daemon` unconditionally passes `-DWITH_MAN=ON` and build-depends on `pandoc` (Haskell).
Under `nodoc`, `drop-build-deps` removes `pandoc` and `patches/0001-honour-nodoc.patch` sets
`-DWITH_MAN=OFF` and skips installing `usr/share/man/` in `dlt-daemon.install` and
`dlt-tools.install`. Libraries, headers, pkg-config metadata, daemons, and tools build unchanged.
