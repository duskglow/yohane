Source: libepoxy
Applies-To: 1.5.10-2
Kind: build-profile
Status: tests restored 2026-12-13

# libepoxy

GL function-pointer management library. Yohane builds it in batch 5 (printing and the graphics base, 2026-12-12).

**The loop.** libepoxy's test suite build-depends on `xvfb` (from xorg-server), and xorg-server build-depends on
`libepoxy-dev`. Debian's archive already has both, so Debian never meets this.

**How.** Built with Debian's `nocheck` profile (`build-profiles`). Only the tests are skipped; `xvfb` is the only
build dependency `nocheck` removes, and the packages are the same.

**Restore** once xorg-server (`xvfb`) is in the archive: remove `build-profiles`, bump `rebuild` (same-version
rebuild, `+0yohaneN`), and rebuild with the tests.

## Tests restored (2026-12-13)

xvfb is in the archive now, so `build-profiles` (`nocheck`) is removed and the package builds with its tests again.
Same-version rebuild: `rebuild` 2, so `+0yohane2`, which sorts above the `+0yohane1` built without tests.
