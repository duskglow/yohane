Source: libxkbcommon
Applies-To: 1.7.0-2
Kind: build-fix + build-profile
Status: tests restored 2026-12-13; still patched (revision 2)

# libxkbcommon

The keyboard keymap library, needed by GTK 4, Wayland compositors and the X server. Yohane builds it in batch 5 (the
graphics base, 2026-12-13).

## drop-build-deps: `graphviz`

libxkbcommon build-depends on `doxygen` and `graphviz` for its API documentation. graphviz needs GTK 2, which can't
be installed until GTK 4 exists, and GTK 4 needs libxkbcommon. doxygen only uses graphviz's `dot` for diagrams, and the
HTML goes into `libxkbcommon-doc` (`Architecture: all`), which Yohane imports rather than builds. The libraries are the
same. Permanent: the built packages don't depend on it.

**Version.** Patched, so `1.7.0-2+1yohane1` (decision 41), checked with `dpkg --compare-versions`.

## build-profiles: `nocheck`

The tests need `xvfb` (the X server, which needs mesa). Only the tests are skipped. Restore once xorg-server is in the
archive: remove `build-profiles` and bump `revision` (the source stays in the `+1` series, decision 43).

## Tests restored (2026-12-13)

`xvfb` is in the archive now, so `build-profiles` (`nocheck`) is removed and the package builds with its tests again.
The source is still patched (see above), and changed, so `revision` is 2: `+1yohane2`, checked with
`dpkg --compare-versions`.
