Source: exim4
Applies-To: excalibur
Kind: bootstrap
Status: restored 2026-12-13 (was: active)

# exim4

**Bootstrap only (decision 16).** During the bootstrap, Yohane builds exim4-daemon-heavy without the MySQL and
PostgreSQL lookups. This keeps large build-dependency chains (MariaDB, PostgreSQL) out of the minimal bootstrap set
(found with `tools/builddeps`' chain report, `T2.why`).

**How:** `drop-build-deps` lists `default-libmysqlclient-dev` and `libpq-dev`. `patches/0001-no-sql-lookups.patch`
adds a step to `debian/rules`' `override_dh_auto_configure`: after the heavy daemon's `Local/Makefile` is set up, it
comments out `LOOKUP_MYSQL` and `LOOKUP_PGSQL`, empties `LOOKUP_INCLUDE` and removes `-lmysqlclient -lpq` from
`LOOKUP_LIBS`, then fails if any uncommented MySQL or PostgreSQL line is left. LDAP and SQLite lookups stay.

**No longer dropped: the X11 libraries (2026-11-26).** `libx11-dev`, `libxaw7-dev`, `libxext-dev`, `libxmu-dev` and
`libxt-dev` were dropped for the eximon X monitor, but no patch to remove eximon was ever written, so stage 2 failed on
`X11/IntrinsicP.h`. Yohane builds all five, so eximon4 builds as in Devuan.

**Restored in the full pass,** once the system rebuilds itself; Snow Halation ships the full-featured build.

## Restored (2026-12-13)

The build dependencies dropped in the bootstrap (`default-libmysqlclient-dev`, `libpq-dev`) are in Yohane's archive now, so `drop-build-deps` and `patches/0001-no-sql-lookups.patch` are removed and the package builds as in Debian again. That brings back MySQL and PostgreSQL lookups in `exim4-daemon-heavy`.

**Version.** It shipped as `4.98.2-1+deb13u7+1yohane1`, and a plain rebuild of the same Debian version (`+0yohane1`) would sort below that. Under decision 43 a version only means "a newer release", so `keep-plus1` keeps it in the `+1` series: `4.98.2-1+deb13u7+1yohane2` (`revision` 2), checked with `dpkg --compare-versions`. The next Debian revision starts again at `+0yohane1`.

## Retired `keep-plus1` (`4.98.2-1+deb13u8`)

Debian security release `4.98.2-1+deb13u8` advances past `4.98.2-1+deb13u7`,
so `keep-plus1` and `revision` are retired and `exim4` returns to plain
unpatched `+0yohane1`.
