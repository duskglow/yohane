# ucx

## Disable optional ROCm GPU offload and MPI perftest (`0001-no-rocm-no-mpi.patch`)

1. Debian's `ucx` enables AMD ROCm (`libamdhip64-dev`, `hipcc`, etc.) on
   `amd64`, which transitively pulls `llvm-toolchain-17` and `g++-14-multilib`
   (32-bit multilib is unsupported on `amd64`-only Yohane).
2. `ucx` also build-depends on `mpi-default-dev` (`openmpi`) while `openmpi`
   build-depends on `libucx-dev`, creating a bootstrap cycle.

Drop the ROCm and MPI build dependencies and configure with
`--without-rocm --without-mpi`.

The temporary `__CPU_SETSIZE` workaround was dropped after
`libniji snapshot-2026-12-31.1` fixed
https://github.com/duskglow/libniji/issues/64 (`revision` `2`).
