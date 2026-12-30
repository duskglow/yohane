# sbcl

## Self-hosting bootstrap via ECL (`0001-bootstrap-with-ecl.patch`)

Debian's `sbcl` package build-depends on `sbcl` on `amd64`, creating a
self-dependency when bootstrapping a new distribution from source. Allow
`sbcl | ecl` in `Build-Depends` on `amd64` and fall back to `/usr/bin/ecl --norc`
when `/usr/bin/sbcl` is not installed; `debian/rules` already performs a full
two-stage self-hosting build (stage 1 via `BOOTSTRAPLISP`, stage 2 compiled by
stage 1 SBCL).

## Temporary `struct _xstate` fallback (`0002-xstate-fallback.patch`)

**Problem.** `src/runtime/x86-64-linux-os.c` accesses `struct _xstate` under
`#ifdef __USE_GNU`. On `libniji 2.39+niji20261229.2-1`, `<signal.h>` does not
yet define `struct _xstate` (https://github.com/duskglow/libniji/issues/63).

**Change.** Temporarily take SBCL's existing `#else` offset fallback
(`((char*)xstate+0x240)[offset * 16]`) until
https://github.com/duskglow/libniji/issues/63 lands in a `libniji` snapshot.
