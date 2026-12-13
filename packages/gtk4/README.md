Source: gtk4
Applies-To: 4.18.6+ds-2
Kind: build-profile
Status: nocheck (bootstrap)

# gtk4

The GTK 4 toolkit. Yohane builds it in batch 5 (the graphics base, 2026-12-13); it also provides
`gtk-update-icon-cache`, which the icon themes (and so GTK 2) need.

**The loop.** GTK 4's tests build-depend on `adwaita-icon-theme` (which needs `gtk-update-icon-cache`, from GTK 4
itself), `fonts-cantarell`, `weston` (a Wayland compositor Yohane doesn't build yet), `xvfb` and the Vulkan drivers.

**How.** Built with Debian's `nocheck` profile (`build-profiles`). Only the tests are skipped; the packages are the
same.

**Restore** once weston is built and the icon themes are in the archive: remove `build-profiles`, bump `rebuild`
(same-version rebuild, `+0yohaneN`), and rebuild with the tests.
