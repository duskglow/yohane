# ucx

## Disable optional ROCm GPU offload and MPI perftest (`0001-no-rocm-no-mpi.patch`)

1. Debian's `ucx` enables AMD ROCm (`libamdhip64-dev`, `hipcc`, etc.) on
   `amd64`, which transitively pulls `llvm-toolchain-17` and `g++-14-multilib`
   (32-bit multilib is unsupported on `amd64`-only Yohane).
2. `ucx` also build-depends on `mpi-default-dev` (`openmpi`) while `openmpi`
   build-depends on `libucx-dev`, creating a bootstrap cycle.

Drop the ROCm and MPI build dependencies and configure with
`--without-rocm --without-mpi` so `libucx0`/`libucx-dev` build cleanly and
unblock `openmpi`, `hdf5`, `gdal`, `vtk9`, `opencv`, and `mlt`.

## Temporary `__CPU_SETSIZE` fallback (`0002-cpu-setsize-fallback.patch`)

`src/ucs/memory/numa.c` uses `__CPU_SETSIZE`, which `<sched.h>` does not yet define on `libniji 2.39+niji20261229.2-1` (https://github.com/duskglow/libniji/issues/64). Define `__CPU_SETSIZE` to `CPU_SETSIZE` until `#64` lands.
