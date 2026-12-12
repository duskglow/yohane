Source: aom
Applies-To: 3.12.1-1+deb13u1
Kind: build-profile
Status: active

# aom

The AV1 codec library. Yohane builds it for libavif (AVIF images: librsvg, chafa, gtk), in batch 5 (printing and
the graphics base, 2026-12-11).

**How:** built with Debian's `nocheck` profile. aom's test suite build-depends on `ffmpeg`, and ffmpeg's own build
dependencies reach about 800 more sources (gtk4, Qt, gstreamer, samba). Only aom's tests are skipped; the library
and tools are the same. **Remove** the profile once Yohane builds ffmpeg, and rebuild with the tests.

## Held for libniji#32 (2026-12-12)

aom builds with `-std=c99 -D_LARGEFILE_SOURCE -D_FILE_OFFSET_BITS=64`. glibc declares `fseeko` and `ftello` under
`_LARGEFILE_SOURCE` alone; libniji's `<stdio.h>` doesn't, so `aomenc.c` stops with an implicit declaration
(`-Werror=implicit-function-declaration`). This is a libniji bug, not aom's, and every snapshot since 2026-11-29.2
behaves the same. Held until libniji fixes it (batch rule: hold what libniji blocks, don't work around it). libavif
waits on aom, and chafa is built without its AVIF loader meanwhile (packages/chafa).
