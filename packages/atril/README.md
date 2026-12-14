Source: atril
Applies-To: 1.26.2-4+deb13u1
Kind: dependency trim (decision 24)
Status: 0001 + drop-build-deps active (batch 7, decision 45)

# atril

Atril is the desktop's document viewer. Yohane builds it without three parts whose libraries it doesn't
build yet: the Caja file-manager extension (MATE's Caja), DVI (TeX Live's kpathsea) and EPUB (WebKitGTK).
0001 sets `--disable-dvi --disable-epub --disable-caja` and drops the Caja files from the install lists;
`drop-build-deps` drops the three libraries. PDF, PostScript, DjVu, XPS and comic books stay.
Restore EPUB with WebKitGTK, DVI with TeX Live.
