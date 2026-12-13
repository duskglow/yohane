Source: libglvnd
Applies-To: 1.7.0-1
Kind: build-profile
Status: tests restored 2026-12-13

# libglvnd

The GL vendor-neutral dispatch library (`libgl-dev`, `libegl-dev`). Yohane builds it in batch 5 (printing and the
graphics base, 2026-12-12).

**The loop.** libglvnd's test suite build-depends on `xvfb`, which comes from xorg-server. xorg-server needs mesa,
and mesa needs libglvnd. Debian's archive already has all three, so Debian never meets this.

**How.** Built with Debian's `nocheck` profile (`build-profiles`). Only the tests are skipped; `xvfb` is the only
build dependency `nocheck` removes, and the packages are the same.

**Restore** once xorg-server (`xvfb`) is in the archive: remove `build-profiles`, bump `rebuild` (same-version
rebuild, `+0yohaneN`), and rebuild with the tests.

## Tests restored (2026-12-13)

xvfb is in the archive now, so `build-profiles` (`nocheck`) is removed and the package builds with its tests again.
Same-version rebuild: `rebuild` 2, so `+0yohane2`, which sorts above the `+0yohane1` built without tests.
