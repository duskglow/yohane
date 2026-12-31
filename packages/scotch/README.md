Source: scotch
Applies-To: excalibur
Kind: build-fix
Status: active

# scotch

**Problem.** `debian/rules` `override_dh_installman` unconditionally renames and symlinks manpages under `debian/scotch/usr/share/man/man1/`, which fails when `DEB_BUILD_OPTIONS` includes `nodoc` (where `dh_installman` is a no-op).

**Change.** Guard the manpage rename/symlink commands in `override_dh_installman` with `ifeq (,$(filter nodoc,$(DEB_BUILD_OPTIONS)))`.
