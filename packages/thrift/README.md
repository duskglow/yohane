# thrift

## Replace `libboost-all-dev` with non-MPI Boost dev packages (`0001-boost-no-mpi.patch`)

`thrift` build-depends on `libboost-all-dev`, which pulls in Boost.MPI
(`libboost-mpi1.83-dev`, not built in Yohane's `boost1.83`). Replacing the
metapackage with the concrete non-MPI Boost development packages satisfies
everything `thrift` actually uses.
