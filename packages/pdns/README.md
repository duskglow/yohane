Source: pdns
Applies-To: 4.9.20-0+deb13u1
Kind: build-fix
Status: active

# pdns

`debian/control` build-depends on the metapackage `libboost-all-dev`, which pulls in Boost MPI
(trimmed in Yohane's `boost1.83`). `0001-no-boost-mpi.patch` replaces `libboost-all-dev` with the
actual Boost development packages PowerDNS uses (`dev`, `program-options`, `serialization`, `test`, `context`).
