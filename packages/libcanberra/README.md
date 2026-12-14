Source: libcanberra
Applies-To: 0.30-18
Kind: dependency trim (decision 24)
Status: 0001, 0002 + drop-build-deps active (batch 7, decision 45)

# libcanberra

libcanberra plays event sounds (pavucontrol and the Xfce panel use it). Yohane builds it without its tdb
sound-lookup cache, because libtdb comes from samba, which Yohane doesn't build yet: `--disable-tdb`
(0001) and `libtdb-dev` in `drop-build-deps`. Restore when samba is built.

The cache's two exported functions, `ca_cache_lookup_sound` and `ca_cache_store_sound`, go with it; 0002
removes them from `debian/libcanberra0.symbols`. No header declares them.
