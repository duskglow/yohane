Source: opendkim
Applies-To: excalibur
Kind: build-fix
Status: active

# opendkim

**Problem.** `debian/rules` `override_dh_installdocs` unconditionally copies and renames README files under `usr/share/doc/`, which fails when `DEB_BUILD_OPTIONS` includes `nodoc` (where `dh_installdocs` does not populate `opendkim-tools/usr/share/doc/opendkim-tools/README`).

**Change.** Guard the `cp`/`mv` commands in `override_dh_installdocs` with `ifeq (,$(filter nodoc,$(DEB_BUILD_OPTIONS)))`.
