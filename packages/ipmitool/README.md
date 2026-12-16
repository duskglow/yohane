Source: ipmitool
Applies-To: 1.8.19-9
Kind: hold
Status: held on libniji#40 (server tools, 2026-12-16)

# ipmitool

The IPMI management tool, one of the server image's default tools (owner 2026-12-16).

`lib/ipmi_sel.c` defines `__USE_XOPEN` itself before including `<time.h>` to get `strptime`. glibc declares it then;
libniji decides what `<time.h>` declares from its own feature level, so the build stops on an implicit declaration
of `strptime` ([libniji#40](https://github.com/duskglow/libniji/issues/40)). Batch rule: hold what libniji blocks, no
workaround. Requeue once a libniji snapshot settles #40.
