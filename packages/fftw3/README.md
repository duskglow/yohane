Source: fftw3
Applies-To: excalibur
Kind: bootstrap
Status: drop-build-deps + 0001 active

# fftw3

## T2 trim (2026-11-24): the MPI variants

**Bootstrap only (decisions 16 and 24).** Yohane builds fftw3 without the MPI variants, because they pull in an MPI implementation. Found with
`tools/builddeps` and the min-cut analysis of 2026-11-24: T2 went from 833 sources to 269 with this batch.

**How:** `drop-build-deps` lists `mpi-default-dev`; `tools/buildone` removes them from `debian/control` with `tools/trimcontrol`. The binary packages that need them may then fail to build; if so, a patch under `patches/` drops them from `debian/control` too, and this section says which.

**Restore** in the full pass, or when a package Yohane ships needs it: remove those names from `drop-build-deps`.

**Batch 7 (2026-12-14):** the rules configure with `--enable-mpi` and call `mpicc`, so the trim needs
`patches/0001-no-mpi.patch`: `--disable-mpi`, and `libfftw3-mpi3` and `libfftw3-mpi-dev` dropped from
`debian/control` and the install rules. Restore: drop 0001 together with the `drop-build-deps` entry.
