Source: graphviz
Applies-To: excalibur
Kind: bootstrap
Status: restored 2026-12-12

# graphviz

## T2 trim (2026-11-24): the GTK 2 plugin

**Bootstrap only (decisions 16 and 24).** Yohane builds graphviz without the GTK 2 plugin, because it pulls in GTK 2. Found with
`tools/builddeps` and the min-cut analysis of 2026-11-24: T2 went from 833 sources to 269 with this batch.

**How:** `drop-build-deps` lists `libgtk2.0-dev`; `tools/buildone` removes them from `debian/control` with `tools/trimcontrol`. The binary packages that need them may then fail to build; if so, a patch under `patches/` drops them from `debian/control` too, and this section says which.

**Restore** in the full pass, or when a package Yohane ships needs it: remove those names from `drop-build-deps`.

## Restored (2026-12-12)

GTK 2 is built (batch 5), so `drop-build-deps` is removed and graphviz builds with `libgtk2.0-dev` and its
`libgvc6-plugins-gtk` package, as in Debian. Without it the build fails at `dh_install` (the GTK and GDK plugins are
missing). The trimmed build only ever lived in the internal bootstrap stages, so the first graphviz Yohane ships is
this unpatched `2.42.4-3+0yohane1`, and no published version sorts above it.
