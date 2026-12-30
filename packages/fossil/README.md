# fossil

## `nodoc` guard (`0001-nodoc-installdocs.patch`)

`debian/rules` unconditionally moves `changes.wiki` to `changelog` in
`execute_after_dh_installdocs`, which fails when built under `nodoc` because
`dh_installdocs` does not install `changes.wiki`. Guard the rename with
`ifeq (,$(filter nodoc,$(DEB_BUILD_OPTIONS)))`.
