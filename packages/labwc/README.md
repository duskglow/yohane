Source: labwc
Applies-To: 0.8.3-1
Kind: libniji workaround
Status: restored 2026-12-29 (100% unpatched; libniji#56 fixed in snapshot-2026-12-29.1)

# labwc

Dropped `0001-libniji-56-fnmatch-gnu-source.patch` now that `libniji snapshot-2026-12-29.1`
exposes `FNM_CASEFOLD` under `-std=c11 -pthread`. Kept in the `+1yohaneN` series at
`revision` 2 (`keep-plus1`) until upstream version moves.
