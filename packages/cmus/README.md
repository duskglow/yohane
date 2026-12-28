# cmus

## `nodoc` fix (`0001-nodoc-rm-f.patch`)

`override_dh_installdocs` in `debian/rules` calls `rm` (without `-f`) on two
completion files under `usr/share/doc/cmus/contrib/`. Under `DEB_BUILD_OPTIONS=nodoc`,
`dh_installdocs` does not install those files, so `rm` fails. Changing `rm` to `rm -f`
lets the `nodoc` build succeed without affecting any installed binaries.
