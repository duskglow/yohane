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
