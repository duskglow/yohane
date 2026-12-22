Source: qrencode
Applies-To: 4.1.1-2
Kind: trim
Status: restored 2026-12-22 (full build with SDL viewer)

# qrencode

`libsdl2-dev` is only for `view_qrcode`, a test viewer built with `--with-tests` and not shipped in any package.
SDL 2 in Yohane would pull in PipeWire, the input-method frameworks and more, so `drop-build-deps` drops it; the
library and the `qrencode` tool are unchanged. Restore when SDL 2 is in Yohane (bump `revision`).

## Restored (2026-12-22)

Removed `drop-build-deps` now that SDL2 is in the archive; kept in `+1` series at `revision` 2 (`keep-plus1`, decision 43).
