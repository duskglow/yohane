# python-zstandard

## `nodoc` guard (`0001-nodoc-sphinx.patch`)

`debian/rules` runs `sphinx-build` and `dh_sphinxdoc` unconditionally even when
building `arch:any` under `nodoc` (where `python3-sphinx` is not installed).
Guard both hooks with `ifeq (,$(filter nodoc,$(DEB_BUILD_OPTIONS)))`.
