Source: gtksourceview4
Applies-To: 4.8.4-6
Kind: dependency trim (decision 24)
Status: 0001 + drop-build-deps active (batch 7, decision 45)

# gtksourceview4

GtkSourceView 4 is mousepad's text widget. Yohane builds it without the catalog for the Glade interface
designer, because Glade needs gjs and SpiderMonkey, which Yohane doesn't build yet: `-Dglade_catalog=false`
and the dev package no longer installs `usr/share/glade` (0001); `libgladeui-dev` in `drop-build-deps`.
Restore when Glade is built.
