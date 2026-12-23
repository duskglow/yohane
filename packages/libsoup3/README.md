Source: libsoup3
Applies-To: 3.6.5-3
Kind: dependency trim (decision 24)
Status: restored 2026-12-23 (full build with NTLM/winbind and PHP/Apache deps; nocheck profile kept)

# libsoup3

libsoup 3 is GNOME's HTTP library (gvfs's http/dav backends and glib-networking's users need it).
`winbind` is only a test dependency (the NTLM tests) and comes from samba, which Yohane doesn't build yet:
it is in `drop-build-deps`, and the NTLM tests skip themselves without it. No patch.

The rules enable every optional feature (`-Dauto_features=enabled`), so dropping winbind also needs
`-Dntlm=disabled` (0001): no NTLM single sign-on through `ntlm_auth`; NTLM with a password still works.
Restore both when samba is built.

The tests need PHP under Apache (`php`, `libapache2-mod-php`), which Yohane doesn't build yet: both are in
`drop-build-deps`, and `build-profiles` sets `nocheck`. Restore when PHP is built.

## Restored (2026-12-22)

Removed `php` and `libapache2-mod-php` from `drop-build-deps` now that PHP 8.4 is in the archive; bumped `revision` to 2.

## Restored (2026-12-23)

Removed `drop-build-deps` (`winbind`) and `0001-rules-no-ntlm.patch` now that Samba is in the archive; kept in `+1` series at `revision` 3 (`keep-plus1`, decision 43).
