# sbcl

Source is 100% unpatched and self-hosted on Yohane's own `sbcl` since
`libniji snapshot-2026-12-30.1` / `2026-12-31.1` fixed
https://github.com/duskglow/libniji/issues/63 (`<signal.h>` `struct _xstate`).
`drop-build-deps` omits `sbcl-source` (unneeded for `arch:any` builds);
`keep-plus1` and `revision` (`2`) preserve monotonic upgrade ordering over
`2:2.5.2-1+1yohane1` until upstream advances past `2:2.5.2-1`.
