Source: xaw3d
Applies-To: 1.5+F-2
Kind: libniji workaround
Status: restored 2026-12-28 (100% unpatched; libniji#53 fixed in snapshot-2026-12-27.1)

# xaw3d

`duskglow/libniji#53` (`<wchar.h>` guarding legacy XPG4 `isw*`/`tow*` declarations under `__USE_MISC`)
is fixed in `libniji snapshot-2026-12-27.1`. `xaw3d` now builds 100% unpatched.
`keep-plus1` and `revision: 2` (`1.5+F-2+1yohane2`) remain only for upgrade ordering above `+1yohane1`.
