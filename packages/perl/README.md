Source: perl
Applies-To: 5.40.1-6+deb13u1
Kind: rebuild
Status: done

# perl

## Rebuild 2 (2026-12-12)

`rebuild` = 2, so this source's binaries are versioned `+0yohane2`. The first stage 4 build (2026-11-30) failed its
test run and shipped built with `nocheck`. Since then, snapshots 2026-12-08.1 to 12-10.2 turned four libc headers
into `.ph` files that don't compile (libniji#31), which stopped perl building with its tests at all. Snapshot
2026-12-11.1 fixed that, and perl now builds and passes its test suite, `check-require` included. This rebuild ships
that build, with `.ph` files generated from the current libc headers.
