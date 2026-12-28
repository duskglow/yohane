# fltk1.4

## `nodoc` fix (`0001-nodoc-installman.patch`)

`override_dh_installman-arch` in `debian/rules` unconditionally creates a
manpage symlink inside `debian/libfltk1.4-dev/usr/share/man/man1/`. Under
`DEB_BUILD_OPTIONS=nodoc`, `dh_installman` skips creating that directory and
`ln` fails. Guarding the symlink on directory existence lets `nodoc` builds
succeed cleanly.
