Source: qt6-base
Applies-To: 6.8.2+dfsg-9+deb13u2
Kind: libniji-workaround
Status: restored 2026-12-23 (unpatched on libniji 2026-12-23.1)

# qt6-base

## Temporary workaround: `enum __ns_rcode` in `qdnslookup_unix.cpp` (2026-12-21)

**Problem.** `src/network/kernel/qdnslookup_unix.cpp` uses the `ns_rcode` typedef from `<arpa/nameser.h>`.
In `libniji` 2026-12-21.1, `<arpa/nameser.h>` declared `enum __ns_rcode` without `typedef enum __ns_rcode ns_rcode;`
(`duskglow/libniji#45`).

## Restored (2026-12-23)

`libniji` `snapshot-2026-12-23.1` fixed `duskglow/libniji#45`. Removed `patches/0001-ns-rcode-enum.patch` and kept
`qt6-base` in the `+1` series at `revision` 2 (`keep-plus1`, decision 43) so it builds completely unpatched.
