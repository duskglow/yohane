Source: qt6-base
Applies-To: 6.8.2+dfsg-9+deb13u2
Kind: libniji-workaround
Status: active

# qt6-base

## Temporary workaround: `enum __ns_rcode` in `qdnslookup_unix.cpp` (2026-12-21)

**Problem.** `src/network/kernel/qdnslookup_unix.cpp` uses the `ns_rcode` typedef from `<arpa/nameser.h>`.
In `libniji` 2026-12-21.1, `<arpa/nameser.h>` declares `enum __ns_rcode` (and `ns_class`, `ns_sect`, `ns_type`
typedefs) but omits `typedef enum __ns_rcode ns_rcode;`.

**Change.** `patches/0001-ns-rcode-enum.patch` uses `enum __ns_rcode` directly in the file-local helper
`prepareQueryBuffer` and its call site (2 lines, no ABI change). Everything else in Qt 6 base (Core, Gui, Widgets,
Network, OpenGL, SQL plugins including MySQL/PgSQL/ODBC/SQLite/Firebird, DBus, PrintSupport, libproxy, LTTng-UST,
qmake6) builds unmodified.

**Restore** once a `libniji` snapshot fixes `duskglow/libniji#45` and adds `typedef enum __ns_rcode ns_rcode;` to `<arpa/nameser.h>`: remove this
patch and keep the source in the `+1` series with `keep-plus1` and `revision` 2 (decision 43).
