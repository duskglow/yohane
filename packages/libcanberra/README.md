Source: libcanberra
Applies-To: 0.30-18
Kind: dependency trim (decision 24)
Status: restored 2026-12-23 (full build with tdb sound cache)

# libcanberra

libcanberra plays event sounds (pavucontrol and the Xfce panel use it). Yohane builds it without its tdb
sound-lookup cache, because libtdb comes from samba, which Yohane doesn't build yet: `--disable-tdb`
(0001) and `libtdb-dev` in `drop-build-deps`. Restore when samba is built.

The cache's two exported functions, `ca_cache_lookup_sound` and `ca_cache_store_sound`, go with it; 0002
removes them from `debian/libcanberra0.symbols`. No header declares them.

## Restored (2026-12-23)

Removed `drop-build-deps` (`libtdb-dev`) and patches now that Samba is in the archive; kept in `+1` series at `revision` 2 (`keep-plus1`, decision 43).
