Source: libyang
Applies-To: 3.12.2-1
Kind: build-fix
Status: active

# libyang

## Honour nodoc for Doxygen HTML docs (2026-12-24)

`debian/rules` already skips `$(MAKE) -C obj-*/ doc` when `nodoc` is in `DEB_BUILD_OPTIONS`,
and `doxygen` is marked `<!nodoc>`, but `debian/libyang-dev.install` unconditionally lists
`doc/html`. `patches/0001-honour-nodoc.patch` drops the `doc/html` line from
`debian/libyang-dev.install` when building with `nodoc`.
