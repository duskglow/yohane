Source: mesa
Applies-To: 25.0.7-2+deb13u1
Kind: build-profile
Status: active (bootstrap)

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
