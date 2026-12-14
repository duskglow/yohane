Source: libcanberra
Applies-To: 0.30-18
Kind: dependency trim (decision 24)
Status: 0001 + drop-build-deps active (batch 7, decision 45)

# libcanberra

libcanberra plays event sounds (pavucontrol and the Xfce panel use it). Yohane builds it without its tdb
sound-lookup cache, because libtdb comes from samba, which Yohane doesn't build yet: `--disable-tdb`
(0001) and `libtdb-dev` in `drop-build-deps`. Restore when samba is built.
