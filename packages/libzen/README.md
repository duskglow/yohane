# libzen

## `nodoc` guard (`0001-nodoc-installdocs.patch`)

`override_dh_installdocs` runs `fromdos debian/*/usr/share/doc/*/*.txt`
unconditionally, which fails under `nodoc` when no `.txt` doc files are
installed. Guard the `fromdos` call with
`ifeq (,$(filter nodoc,$(DEB_BUILD_OPTIONS)))`.
