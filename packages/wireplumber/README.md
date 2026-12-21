Source: wireplumber
Applies-To: 0.5.8-2
Kind: build-fix
Status: 0001 active

# wireplumber

## 0001: keep doxygen under nodoc

`debian/control` marks `doxygen <!nodoc>`, but `docs/meson.build` requires `doxygen` whenever
`-Dintrospection=enabled` even with `-Ddoc=disabled`. `patches/0001-doxygen-always.patch` drops the
`<!nodoc>` restriction on `doxygen`; HTML documentation (`wireplumber-doc`) is still skipped under `nodoc`.
Version is `0.5.8-2+1yohane1` (decision 41).
