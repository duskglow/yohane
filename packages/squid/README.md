Source: squid
Applies-To: 6.13-2+deb13u4 (excalibur)
Kind: dependency trim (decision 24)
Status: restored 2026-12-23 (full build with tdb helpers)

# squid

Added in batch 2 of the new packages (2026-12-06).

## Without tdb (2026-12-06)

**Permanent for the server set (decision 24).** Yohane builds squid without `libtdb-dev`.

**Why:** in trixie, tdb is built by the samba source, so squid's build dependency on it brings in samba and, through
it, ceph: about 60 of batch 2's new sources. squid uses tdb only for the database behind one external ACL helper
(`ext_session_acl`'s persistent session store); the proxy itself doesn't need it.

**How:** `drop-build-deps` lists `libtdb-dev`; `tools/buildone` removes it from `debian/control` with
`tools/trimcontrol`. Debian's rules name the external ACL helpers explicitly, and configure stops when a named
helper can't be built, so patch `0001-no-tdb-helpers.patch` (2026-12-07) leaves the two that need tdb out of
`--enable-external-acl-helpers` and their man pages out of `squid.install`: `ext_session_acl` (session
tracking) and `ext_time_quota_acl` (time quotas). `ext_session_acl` could fall back to Berkeley DB, but its
database would then differ from Debian's, so it is left out instead. Every other helper is unchanged.

**Restore** when samba joins the release: remove the line from `drop-build-deps` and drop the patch.

## Architecture: all packages (2026-12-08)

`squid-common` (the shared configuration, error pages and icons; `squid` depends on it) is Architecture: all. Since
Yohane patches squid, its arch:all packages are Yohane's builds too, not imports: they come from the indep stage.
That stage normally builds in the stage 1 root, which lacks squid's build dependencies (batch 2 is built in stage 4
only), so `indep-root` builds them in the stage 4 root instead, as for rustc.

## Restored (2026-12-23)

Removed `drop-build-deps` (`libtdb-dev`) and `0001-no-tdb-helpers.patch` now that Samba is in the archive; kept in `+1` series at `revision` 2 (`keep-plus1`, decision 43).
