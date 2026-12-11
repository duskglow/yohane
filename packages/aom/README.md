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
