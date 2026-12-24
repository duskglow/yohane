Source: atril
Applies-To: 1.26.2-4+deb13u1
Kind: dependency trim (decision 24)
Status: 0001 + drop-build-deps active (batch 7, decision 45)

# atril

Atril is the desktop's document viewer. Yohane builds it without four parts whose libraries it doesn't
build yet: the Caja file-manager extension (MATE's Caja), DVI (TeX Live's kpathsea), SyncTeX (jumping
between a PDF and its TeX source; TeX Live's libsynctex) and EPUB (WebKitGTK). 0001 sets
`--disable-dvi --disable-epub --disable-caja --disable-synctex` and drops the Caja files from the install
lists; `drop-build-deps` drops the four libraries. PDF, PostScript, DjVu, XPS and comic books stay.
Restore EPUB with WebKitGTK, DVI and SyncTeX with TeX Live.

Without SyncTeX and EPUB, `libatrildocument` loses its three SyncTeX functions and `libatrilview` the EPUB
web view (`ev_web_view_*`) and `ev_view_highlight_forward_search`; 0002 removes them from the symbols files.
Restore together with 0001.

## Partly restored (2026-12-24): DVI, SyncTeX, and EPUB back

With TeX Live (`libkpathsea-dev`, `libsynctex-dev`) and WebKit2GTK (`libwebkit2gtk-4.1-dev`)
built, DVI, SyncTeX, and EPUB support are restored and `0002-symbols-no-synctex-epub.patch` is
removed. Only `libcaja-extension-dev` (`--disable-caja`) remains trimmed at `revision` 2.
