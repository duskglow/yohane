Source: libsoup2.4
Applies-To: 2.74.3-10.1
Kind: trim
Status: 0001 + drop-build-deps active (alpha 4 desktop: xfce4-weather-plugin)

# libsoup2.4

The old libsoup 2.4 is here for xfce4-weather-plugin (part of xfce4-goodies).

Its build depends on `winbind`, from Samba, so that configure finds Samba's `ntlm_auth` helper. libsoup then uses
it for NTLM single sign-on with the logged-in Windows domain account. Samba is a large build in Yohane (its own
build dependencies reach Ceph, GlusterFS and the MinGW cross compilers), so `drop-build-deps` drops `winbind`
and 0001 sets `-Dntlm=disabled` (Debian's rules enable every auto feature, so configure would otherwise stop).
NTLM with a user name and password still works; only the domain single sign-on through `ntlm_auth` is gone.

Restore: drop both once Samba is in Yohane, and bump `revision`.

Its Architecture: all packages (`libsoup2.4-common`, the docs) are Yohane builds from the indep stage.
