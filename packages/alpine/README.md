# alpine

## `nodoc` fix (`0001-nodoc-installman.patch`)

`override_dh_installman-arch` unconditionally renames `pico.1` to `pico.alpine.1`.
Under `DEB_BUILD_OPTIONS=nodoc`, `dh_installman` skips installing manpages, so `mv`
fails. Guarding `mv` on file existence fixes `nodoc` builds cleanly.
