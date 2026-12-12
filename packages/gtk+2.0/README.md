Source: gtk+2.0
Applies-To: 2.24.33-7
Kind: build-profile
Status: active (bootstrap)

# gtk+2.0

The GTK 2 toolkit. Yohane builds it in batch 5 (printing and the graphics base, 2026-12-12), for graphviz.

**The loop.** gtk+2.0's tests build-depend on `xvfb`, from xorg-server, which needs mesa and the X stack this batch
is still building. Same loop as libglvnd, libepoxy and at-spi2-core.

**How.** Built with Debian's `nocheck` profile (`build-profiles`). Only the tests are skipped; the packages are the
same.

**Restore** once xorg-server (`xvfb`) is in the archive: remove `build-profiles`, bump `rebuild` (same-version
rebuild, `+0yohaneN`), and rebuild with the tests.
