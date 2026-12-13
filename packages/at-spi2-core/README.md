Source: at-spi2-core
Applies-To: 2.56.2-1+deb13u2
Kind: build-profile
Status: tests restored 2026-12-13

# at-spi2-core

The accessibility bus, ATK and the ATK bridge (`libatk1.0-dev`, which gtk+2.0 needs). Yohane builds it in batch 5
(printing and the graphics base, 2026-12-12).

**The loop.** at-spi2-core's test suite build-depends on `xvfb` (from xorg-server, which itself waits on mesa and
libglvnd) and on the `at-spi2-core` package itself, which can't exist before its first build. Debian's archive
already has both, so Debian never meets this.

**How.** Built with Debian's `nocheck` profile (`build-profiles`). Only the tests are skipped; `xvfb` and
`at-spi2-core` are the only build dependencies `nocheck` removes, and the packages are the same.

**Restore** once xorg-server (`xvfb`) and this first build are in the archive: remove `build-profiles`, bump
`rebuild` (same-version rebuild, `+0yohaneN`), and rebuild with the tests.

## Tests restored (2026-12-13)

xvfb is in the archive now, so `build-profiles` (`nocheck`) is removed and the package builds with its tests again.
Same-version rebuild: `rebuild` 2, so `+0yohane2`, which sorts above the `+0yohane1` built without tests.
