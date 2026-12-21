Source: libproxy
Applies-To: 0.5.9-1
Kind: bootstrap-profile
Status: active

# libproxy

Proxy configuration library (`libproxy1v5`, `libproxy-dev`), built for Qt 5, Qt 6, and `glib-networking`.

**How:** `build-profiles` sets Debian's `stage1` profile, which skips the WebKit2GTK / JavaScriptCoreGTK
PAC runner and KDE KConfig build dependencies (`<!stage1>`).

**Restore** once WebKit2GTK and KDE Frameworks are built: remove `build-profiles`.
