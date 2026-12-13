Source: libgudev
Applies-To: 238-6
Kind: build-profile
Status: nocheck (bootstrap)

# libgudev

GObject bindings for libudev, needed by colord, gst-plugins-base and GTK 4. Yohane builds it in batch 5 (the graphics
base, 2026-12-13).

**How.** Built with Debian's `nocheck` profile: the tests need `umockdev` and `locales-all`, which Yohane doesn't
build yet. Only the tests are skipped; the packages are the same.

**Restore** once umockdev is built: remove `build-profiles`, bump `rebuild` (same-version rebuild, `+0yohaneN`).
