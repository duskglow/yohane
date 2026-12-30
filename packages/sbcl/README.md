# sbcl

## Self-hosting bootstrap via ECL (`0001-bootstrap-with-ecl.patch`)

Debian's `sbcl` package build-depends on `sbcl` on `amd64`, creating a
self-dependency when bootstrapping a new distribution from source. Allow
`sbcl | ecl` in `Build-Depends` on `amd64` and fall back to `/usr/bin/ecl --norc`
when `/usr/bin/sbcl` is not installed; `debian/rules` already performs a full
two-stage self-hosting build (stage 1 via `BOOTSTRAPLISP`, stage 2 compiled by
stage 1 SBCL).
