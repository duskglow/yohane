Source: qrencode
Applies-To: 4.1.1-2
Kind: trim
Status: drop-build-deps active (alpha 4 desktop: xfce4-clipman-plugin)

# qrencode

`libsdl2-dev` is only for `view_qrcode`, a test viewer built with `--with-tests` and not shipped in any package.
SDL 2 in Yohane would pull in PipeWire, the input-method frameworks and more, so `drop-build-deps` drops it; the
library and the `qrencode` tool are unchanged. Restore when SDL 2 is in Yohane (bump `revision`).
