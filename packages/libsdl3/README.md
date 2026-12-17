Source: libsdl3
Applies-To: 3.2.10+ds-1
Kind: dependency trim
Status: active

# libsdl3

## Without fcitx-libs-dev (2026-12-17)

`fcitx-libs-dev` pulls in fcitx 4 and its chain, which the media batch cuts (decision 24). SDL 3 talks to input
methods over D-Bus at run time, so `drop-build-deps` removes `fcitx-libs-dev` and nothing else changes (IBus support
stays). SDL 3 is what `sdl2-compat` (Debian's SDL 2) runs on. The version is `3.2.10+ds-1+1yohane1` (decision 41).

**Restore** if fcitx is ever built: remove `drop-build-deps`.
