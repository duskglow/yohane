Source: mesa
Applies-To: 25.0.7-2+deb13u1
Kind: build-profile
Status: restored 2026-12-13 (VA-API back; #33 and #35 fixed)

# mesa

The OpenGL, Vulkan and video drivers. Yohane builds it in batch 5 (printing and the graphics base, 2026-12-12).

**The loop.** mesa build-depends on `libva-dev` for its VA-API video drivers. libva build-depends on `libgl-dev`
(libglvnd), whose `libglx0` depends on `libglx-mesa0`, which mesa builds. Debian's archive already has both, so
Debian never meets this.

**How.** Built with mesa's own bootstrap profile `pkg.mesa.nolibva` (`build-profiles`), which Debian ships for this
purpose. It drops the `libva-dev` build dependency, the VA-API drivers (`-Dgallium-va`, `-Dvideo-codecs`) and the
`mesa-va-drivers` package. Everything else is the same. No source change, so the version is `+0yohane1`.

**Restore** once libva is in the archive: remove `build-profiles`, bump `rebuild` (same-version rebuild,
`+0yohane2`, which sorts above this build), and rebuild. That brings `mesa-va-drivers` back.

## Held for libniji#33

The `nolibva` build (2026-12-12) fails in `src/gallium/auxiliary/rtasm/rtasm_execmem.c`. That file defines
`MAP_ANONYMOUS` as `MAP_ANON` when it isn't defined yet, before it includes `<sys/mman.h>`. libniji's header
then keeps that definition and defines `MAP_ANON` as `MAP_ANONYMOUS`, so the two expand into each other and the
compile fails with `'MAP_ANONYMOUS' undeclared`. With glibc the same file compiles. This is a libniji bug
([libniji#33](https://github.com/duskglow/libniji/issues/33)), not mesa's. Held until libniji fixes it (batch rule:
hold what libniji blocks, don't work around it). libva, libepoxy, x11-utils, xorg-server and the rest of the X and
Wayland stack wait on mesa.

## Held for libniji#35 (#33 fixed in snapshot 2026-12-12.3)

With #33 fixed, the build gets most of the way and stops in the Rust OpenCL frontend (rusticl). It generates its
libc bindings with bindgen, and libniji declares `malloc` and friends with `long unsigned int` instead of `size_t`,
so bindgen emits `c_ulong` (`u64`), and `malloc(bin.len())` (a `usize`) doesn't compile. This is a libniji bug
([libniji#35](https://github.com/duskglow/libniji/issues/35)), not mesa's. Building mesa without rusticl would only
work around it, so mesa stays held (batch rule).

## Restored: VA-API (2026-12-13)

libva is built (on snapshot 2026-12-13.1, after #35), so `build-profiles` (`pkg.mesa.nolibva`) is removed and mesa
builds as in Debian, with its VA-API video drivers (`mesa-va-drivers`) and every video codec. Same-version rebuild:
`rebuild` 2, so `25.0.7-2+deb13u1+0yohane2`, which sorts above the `+0yohane1` bootstrap build (checked with
`dpkg --compare-versions`).
