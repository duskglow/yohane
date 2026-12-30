# pari

## `nodoc` guard on `examples/Makefile` (`0001-nodoc-examples.patch`)

`debian/rules` removes and replaces `examples/Makefile` after `dh_installexamples`, which fails under `nodoc` because `dh_installexamples` does not install examples. Guard those two commands with `ifeq (,$(filter nodoc,$(DEB_BUILD_OPTIONS)))`.
