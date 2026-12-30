# firebird3.0

## Build required manpages under `nodoc` (`0001-nodoc-manuals.patch`)

`debian/make_packages.sh` unconditionally installs `debian/man/*.1` and `*.8` (for `update-alternatives`) even when `nodoc` is set, while `debian/rules` cleared `MANUALS_BASE_*` under `nodoc`. Always build the `pod2man` manpages.
