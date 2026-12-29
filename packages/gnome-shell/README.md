Source: gnome-shell
Applies-To: 48.7-0+deb13u2
Kind: libniji workaround
Status: restored 2026-12-29 (100% unpatched; libniji#57 fixed in snapshot-2026-12-29.1)

# gnome-shell

Dropped `0001-libniji-57-link-dynamic.patch` now that `libniji snapshot-2026-12-29.1`
declares `_DYNAMIC` in `<link.h>`. Kept in the `+1yohaneN` series at `revision` 2
(`keep-plus1`, with `indep-root: stage4` for `gnome-shell-common`) until upstream version moves.
