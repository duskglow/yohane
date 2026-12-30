# mpich

## Disable optional Slurm PMI (`0001-no-slurm-break-hdf5-cycle.patch`)

Breaks the three-way bootstrap cycle `mpich` -> `slurm-wlm` -> `hdf5` -> `mpich` by disabling optional `--with-slurm` on `amd64` (MPICH retains full PMIx, UCX, and libfabric support).
