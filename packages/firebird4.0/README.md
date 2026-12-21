Source: firebird4.0
Applies-To: 4.0.5.3140.ds6-17+deb13u1
Kind: build-fix
Status: active

# firebird4.0

## Build fix: honour nodoc in debian/rules (2026-12-21)

**Problem.** Yohane builds with the `nodoc` build profile. Under `nodoc`, `debian/rules` clears `MANUALS_BASE_USR`
and `MANUALS_BASE_SYS`, so `debian/man/*.gz` are not generated, while `debian/firebird4.0-utils.install` still
requires them and `dh_install` aborts. Likewise, `override_dh_installdocs-indep` and `override_dh_link-indep` assume
`dh_installdocs`/`dh_installexamples` populated `firebird4.0-doc` and `firebird4.0-examples`.

**Change.** `patches/0001-honour-nodoc.patch` always builds the `pod2man` manpages and guards the indep
`firebird4.0-doc`/`firebird4.0-examples` post-processing behind `nodoc`. `indep-root` is set to `stage4` so the
`Architecture: all` companion packages (`firebird4.0-common`, `firebird4.0-common-doc`, `firebird-utils`, etc.)
build at the matching `+1yohane1` version.
