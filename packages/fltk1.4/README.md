# fltk1.4

## `nodoc` fix (`0001-nodoc-installman.patch`)

`override_dh_installman-arch` in `debian/rules` unconditionally creates a
manpage symlink inside `debian/libfltk1.4-dev/usr/share/man/man1/`, and
`override_dh_missing-arch` only excludes `usr/include/Fl`. Under
`DEB_BUILD_OPTIONS=nodoc`, `dh_installman` skips installing manpages, so both
`ln` and `dh_missing` fail. Guarding the symlink and passing `-Xusr/share/man`
(matching `override_dh_missing-indep`) lets `nodoc` builds succeed cleanly.
