Source: fluxbox
Applies-To: 1.3.7-1
Kind: libniji workaround
Status: restored 2026-12-28 (100% unpatched; libniji#52 fixed in snapshot-2026-12-27.1)

# fluxbox

`duskglow/libniji#52` (`gencat` `$ codeset=` support for legacy single-byte encodings) is fixed in
`libniji snapshot-2026-12-27.1`. `fluxbox` now builds 100% unpatched with full NLS enabled.
`keep-plus1` and `revision: 2` (`1.3.7-1+1yohane2`) remain only for upgrade ordering above `+1yohane1`.
