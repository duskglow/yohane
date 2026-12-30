# gedit

## `nodoc` `gtk_doc` disable & dropped `libpeas-doc` (`0001-nodoc-gtk-doc.patch`)

`gedit` unconditionally enables `-Dgtk_doc=true` and build-depends on
`libpeas-doc` (which is skipped under `nodoc`). Drop `libpeas-doc` and disable
`-Dgtk_doc=false` when building with `nodoc`.
