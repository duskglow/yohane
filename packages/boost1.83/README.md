Source: boost1.83
Applies-To: excalibur
Kind: bootstrap
Status: active

# boost1.83

## T2 trim (2026-11-24): Boost.MPI and the documentation

**Bootstrap only (decisions 16 and 24).** Yohane builds boost1.83 without Boost.MPI and the documentation, because they pull in an MPI implementation and texlive. Found with
`tools/builddeps` and the min-cut analysis of 2026-11-24: T2 went from 833 sources to 269 with this batch.

**How:** `drop-build-deps` lists `mpi-default-dev`, `texlive-latex-base`; `tools/buildone` removes them from `debian/control` with `tools/trimcontrol`. The binary packages that need them may then fail to build; if so, a patch under `patches/` drops them from `debian/control` too, and this section says which.

**Restore** in the full pass, or when a package Yohane ships needs it: remove those names from `drop-build-deps`.

## Patch: no MPI binary packages (0001-no-mpi.patch, 2026-12-08)

With `mpi-default-dev` dropped, b2 skips Boost.MPI and the parallel graph library, and `dh_install` stopped on the
missing `libboost_mpi_python313.so.1.83.0` (first seen once libniji's snapshot-2026-12-08.1 let the fiber library
build). The patch removes the six binary packages that need MPI from `debian/control`: `libboost-mpi1.83.0`,
`libboost-mpi1.83-dev`, `libboost-mpi-python1.83.0`, `libboost-mpi-python1.83-dev`, `libboost-graph-parallel1.83.0`
and `libboost-graph-parallel1.83-dev`. They also go from `libboost1.83-all-dev`'s dependencies. In `debian/rules` it
removes them from the library list, drops `using mpi` and `--with-mpi`, passes `--without-mpi --without-graph_parallel`,
and removes the mpi-python packaging steps. Nothing Yohane builds uses these packages.

**Restore** together with `mpi-default-dev`: drop the patch.

## Partly restored (2026-12-24): TeX Live restored

With TeX Live built, `texlive-latex-base` is removed from `drop-build-deps`; only
`mpi-default-dev` and `0001-no-mpi.patch` remain until an MPI implementation is built.
