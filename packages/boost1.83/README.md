Source: boost1.83
Applies-To: excalibur
Kind: bootstrap
Status: retired

# boost1.83

Unpatched since Wave 34 (2027-01-01): `mpi-default-dev` (`openmpi`, built in Wave 31) and TeX Live are both in `snowhalation`, so the bootstrap `0001-no-mpi.patch` and `drop-build-deps` trims were dropped to restore `libboost-mpi1.83*` and `libboost-graph-parallel1.83*` (needed by `coin3`, `flann`, `freecad`, etc.).

`keep-plus1` and `revision` (`2`) preserve monotonic upgrade ordering over `1.83.0-4.2+1yohane1+0yohane1` until upstream advances past `1.83.0-4.2`.
