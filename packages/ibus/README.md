Source: ibus
Applies-To: 1.5.32-2
Kind: build-fix
Status: active

# ibus

## Build fix: gtk-doc-tools under nodoc (2026-12-17)

debian/control marks `gtk-doc-tools` `<!nodoc>`, but `dh_autoreconf` runs `gtkdocize` (configure.ac uses the gtk-doc
macros) whatever the profile, so a nodoc build stops at "gtkdocize failed". `patches/0001-gtk-doc-tools-always.patch`
makes the build dependency unconditional; the documentation itself is still skipped under nodoc. Media batch (SDL's
input-method support). The version is `1.5.32-2+1yohane1` (decision 41).
