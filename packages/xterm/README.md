# xterm

## Temporary `__FDS_BITS` workaround (`0001-fds-bits-workaround.patch`)

`<sys/select.h>` on `libniji 2.39+niji20261229.2-1` does not define `__FDS_BITS(set)` (https://github.com/duskglow/libniji/issues/66), causing `<X11/Xpoll.h>` to fall back to `->__fds_bits` while `fd_set` uses `fds_bits` under `_XOPEN_SOURCE=700`. Define `__FDS_BITS(set)` before `<X11/Xpoll.h>` until `#66` lands.
