Source: libsoup2.4
Applies-To: 2.74.3-10.1
Kind: trim
Status: partly restored 2026-12-23 (NTLM/winbind restored; nocheck,noinsttest kept until php-xmlrpc)

# libsoup2.4

The old libsoup 2.4 is here for xfce4-weather-plugin (part of xfce4-goodies).

Its build depends on `winbind`, from Samba, so that configure finds Samba's `ntlm_auth` helper. libsoup then uses
it for NTLM single sign-on with the logged-in Windows domain account. Samba is a large build in Yohane (its own
build dependencies reach Ceph, GlusterFS and the MinGW cross compilers), so `drop-build-deps` drops `winbind`
and 0001 sets `-Dntlm=disabled` (Debian's rules enable every auto feature, so configure would otherwise stop).
NTLM with a user name and password still works; only the domain single sign-on through `ntlm_auth` is gone.

Its tests run against Apache with PHP, neither in Yohane, so `build-profiles` sets Debian's `nocheck` and
`noinsttest`: the build skips the tests and leaves out `libsoup2.4-tests` (the installed tests, which need
Apache and PHP at run time too). Restore when Apache and PHP are in Yohane.

Restore: drop `drop-build-deps` and 0001 once Samba is in Yohane, and bump `revision`.

Its Architecture: all packages (`libsoup2.4-common`, the docs) are Yohane builds from the indep stage.

## Restored (2026-12-23)

Removed `drop-build-deps` (`winbind`) and `0001-rules-ntlm-disabled.patch` now that Samba is in the archive; kept in `+1` series at `revision` 2 (`keep-plus1`, decision 43).
