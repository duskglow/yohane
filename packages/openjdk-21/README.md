Source: openjdk-21
Applies-To: 21.0.13.1+2-1~deb13u1
Kind: bootstrap-profile
Status: active

# openjdk-21

OpenJDK 21 requires an existing JDK 20 or 21 as `BOOTJDK_HOME`. Following decision 32 (same pattern as `rustc` and
`golang-1.24`), Yohane bootstraps it in two steps:

1. Build the seed source `21.0.13.1+2-1~deb13u1~ystage0` (in the `seeds` suite): Debian's source plus an
   `orig-jdkseed` component holding Debian's verified `openjdk-21-jdk-headless` (`BOOTJDK_HOME := $(CURDIR)/jdkseed`,
   with the bootstrap JDK build-dep marked `[!amd64]`).
2. Immediately self-host the unmodified `21.0.13.1+2-1~deb13u1` against that `~ystage0` build in `stage4`, replacing
   it so the seed never enters `snowhalation`.

**Build profile:** `build-profiles` sets `nocheck` because the JTreg test harness (`jtreg8`, `libtestng7-java`,
`libasmtools-java`) is not in the archive yet.

**Restore** once `jtreg8` and its Java test dependencies are in the archive: remove `build-profiles`.

## Build fix: recognise `excalibur`/`snowhalation` for GCC 14 (2026-12-23)

`debian/rules` selects the GCC version by `lsb_release --codename --short`, defaulting to `gcc-16` for unrecognised
codenames. `patches/0001-distrel-gcc14.patch` adds `excalibur` and `snowhalation` to the `trixie` (`gcc-14`) branch.
