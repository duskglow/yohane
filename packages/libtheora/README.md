Source: libtheora
Applies-To: 1.2.0~alpha1+dfsg-6
Kind: build-profile
Status: restored 2026-12-22 (full build with SDL player)

# libtheora

The Theora video codec, needed by gst-plugins-base on the way to GTK 4. Yohane builds it in batch 5 (2026-12-13).

**How.** Built with Debian's own profile `pkg.libtheora.nosdl`, which leaves out the SDL 1.2 build dependency. SDL is
used only by an example player; the codec libraries are the same. No source change, so the version is `+0yohane1`.

**Restore** once SDL is built: remove `build-profiles` and bump `rebuild` (same-version rebuild, `+0yohane2`).

## Restored (2026-12-22)

Removed `pkg.libtheora.nosdl` from `build-profiles` now that SDL is in the archive; set `rebuild` to 2 (`+0yohane2`).
