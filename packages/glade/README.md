Source: glade
Applies-To: 3.40.0-6
Kind: build-fix
Status: active

# glade

`man/meson.build` asserts `xsltproc` (pulled by `gtk-doc-tools`) unconditionally under
`-Dauto_features=enabled`, even when `debian/control` marks `gtk-doc-tools <!nodoc>`.
`0001-gtk-doc-tools-unconditional.patch` removes `<!nodoc>` from `gtk-doc-tools`.
