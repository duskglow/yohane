Source: gst-plugins-good1.0
Applies-To: 1.26.2-1+deb13u3
Kind: dependency trim
Status: restored 2026-12-22 (full build with Qt 5 and Qt 6 plugins)

# gst-plugins-good1.0

## Without the Qt plugins (2026-12-17)

Yohane doesn't build Qt 5 or Qt 6 yet. `patches/0001-no-qt.patch` removes the `gstreamer1.0-qt5` and
`gstreamer1.0-qt6` packages from debian/control; debian/rules already configures `-Dqt5=disabled` and `-Dqt6=disabled`
when those packages aren't built. `drop-build-deps` removes the Qt build dependencies. Every other plugin, including
`gstreamer1.0-gtk3` and `gstreamer1.0-pulseaudio`, builds as in Debian. Media batch (decision 24). The version is
`1.26.2-1+deb13u3+1yohane1` (decision 41).

**Restore** once Qt is built: remove the patch and `drop-build-deps`.

## Restored (2026-12-22)

Removed `drop-build-deps` and `0001-no-qt.patch` now that Qt 5 and Qt 6 (including declarative, tools, wayland, x11extras, shadertools) are in the archive; kept in `+1` series at `revision` 2 (`keep-plus1`, decision 43).
