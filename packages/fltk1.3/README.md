Source: fltk1.3
Applies-To: 1.3.11-2
Kind: build-fix
Status: active

# fltk1.3

## Build fix: honour nodoc in override_dh_installman-arch (2026-12-23)

Under `nodoc`, `dh_installman` installs no manpages, so `override_dh_installman-arch`'s `ln -snfv fltk-config.1 ...`
fails because `debian/libfltk1.3-dev/usr/share/man/man1/` does not exist. `patches/0001-honour-nodoc.patch` skips the
symlink when `nodoc` is set in `DEB_BUILD_OPTIONS`. `indep-root` is set to `stage4` for `libfltk1.3-compat-headers`.
