Source: squid
Applies-To: 6.13-2+deb13u4 (excalibur)
Kind: dependency trim (decision 24)
Status: active

# squid

Added in batch 2 of the new packages (2026-12-06).

## Without tdb (2026-12-06)

**Permanent for the server set (decision 24).** Yohane builds squid without `libtdb-dev`.

**Why:** in trixie, tdb is built by the samba source, so squid's build dependency on it brings in samba and, through
it, ceph: about 60 of batch 2's new sources. squid uses tdb only for the database behind one external ACL helper
(`ext_session_acl`'s persistent session store); the proxy itself doesn't need it.

**How:** `drop-build-deps` lists `libtdb-dev`; `tools/buildone` removes it from `debian/control` with
`tools/trimcontrol`. squid's configure checks for tdb and builds the helpers that need it only when it is found.
If the build needs more than that, a patch goes under `patches/` and this section says so.

**Restore** when samba joins the release: remove the line from `drop-build-deps`.
