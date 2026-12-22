Source: glib-networking
Applies-To: 2.80.1-1
Kind: dependency trim (decision 24)
Status: restored 2026-12-22 (full build with libproxy)

# glib-networking

glib-networking gives GIO its TLS and proxy support (libsoup, gvfs and Firefox's GTK parts use it). Yohane
builds it without libproxy, which needs WebKitGTK's JavaScript engine to run proxy auto-config (PAC)
scripts: `-Dlibproxy=disabled` (0001), `libproxy-dev` in `drop-build-deps`. GIO still follows the
desktop's proxy settings through the GNOME proxy resolver. Restore with WebKitGTK and libproxy.

Without libproxy there is no `glib-pacrunner`, the only content of `glib-networking-services`; 0002 empties
its install list. The package stays (empty), because `glib-networking` depends on it by version.

## Restored (2026-12-22)

Removed `drop-build-deps` and patches now that `libproxy` is in the archive; kept in `+1` series at `revision` 2 (`keep-plus1`, decision 43).
