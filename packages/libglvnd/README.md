Source: libglvnd
Applies-To: 1.7.0-1
Kind: build-profile
Status: active (bootstrap)

# libglvnd

The GL vendor-neutral dispatch library (`libgl-dev`, `libegl-dev`). Yohane builds it in batch 5 (printing and the
graphics base, 2026-12-12).

**The loop.** libglvnd's test suite build-depends on `xvfb`, which comes from xorg-server. xorg-server needs mesa,
and mesa needs libglvnd. Debian's archive already has all three, so Debian never meets this.

**How.** Built with Debian's `nocheck` profile (`build-profiles`). Only the tests are skipped; `xvfb` is the only
build dependency `nocheck` removes, and the packages are the same.

**Restore** once xorg-server (`xvfb`) is in the archive: remove `build-profiles`, bump `rebuild` (same-version
rebuild, `+0yohaneN`), and rebuild with the tests.
