Source: tinygltf
Applies-To: 2.9.5+dfsg-1
Kind: bootstrap
Status: restored 2026-12-26 (100% unpatched; libniji#48 fixed in snapshot-2026-12-26.1 and catch imported)

# tinygltf

`duskglow/libniji#48` (`<assert.h>` re-declaring `__assert_fail` inside `#pragma GCC visibility push(hidden)`)
is fixed in `libniji snapshot-2026-12-26.1`, and `catch` is now in Yohane's archive. `tinygltf` builds 100%
unpatched with its full test suite enabled. `keep-plus1` and `revision: 2` (`2.9.5+dfsg-1+1yohane2`) remain
only for upgrade ordering above `+1yohane1+0yohane1`.
