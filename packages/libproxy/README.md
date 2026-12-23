Source: libproxy
Applies-To: 0.5.9-1
Kind: bootstrap-profile
Status: partly restored 2026-12-23 (full build with JavaScriptCoreGTK PAC runner; nocheck until KF5)

# libproxy

Proxy configuration library (`libproxy1v5`, `libproxy-dev`), built for Qt 5, Qt 6, and `glib-networking`.

**How:** `build-profiles` sets Debian's `stage1` profile, which skips the WebKit2GTK / JavaScriptCoreGTK
PAC runner and KDE KConfig build dependencies (`<!stage1>`).

**Restore** once WebKit2GTK and KDE Frameworks are built: remove `build-profiles`.

## Restored (2026-12-23)

Switched `build-profiles` from `stage1` to `nocheck` now that `webkit2gtk` (`libjavascriptcoregtk-4.1-dev`) is in the archive, enabling GNOME config and PAC runner support; bumped `rebuild` to 2.
