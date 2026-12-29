# libbit-vector-perl

## `nodoc` fix (`0001-nodoc-examples.patch`)

`override_dh_installexamples` runs `sed -i` over `usr/share/doc/.../examples/*`
unconditionally, which fails under `DEB_BUILD_OPTIONS=nodoc`. Guarding on
directory existence lets `nodoc` builds succeed cleanly.
