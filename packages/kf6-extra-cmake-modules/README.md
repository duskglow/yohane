Source: kf6-extra-cmake-modules
Applies-To: 6.13.0-1
Kind: build-fix
Status: active

# kf6-extra-cmake-modules

## Honour nodoc for Sphinx manpages (2026-12-24)

`python3-sphinx` is marked `<!nodoc>` in `debian/control`, so manpages are not built under
`nodoc`, but `debian/extra-cmake-modules.install` unconditionally lists `usr/share/man`.
`patches/0001-honour-nodoc.patch` skips installing `usr/share/man` when `nodoc` is set.
