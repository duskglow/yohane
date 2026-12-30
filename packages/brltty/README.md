# brltty

## `brltty-udeb` libc6 dependency check (`0001-udeb-allow-libc6.patch`)

`debian/rules` checks that `brltty-udeb` only depends on `*-udeb` packages or
`preseed-common`. Because Yohane ships `libc6` directly (without `libc6-udeb`),
`dh_shlibdeps` emits `libc6 (>= 2.39)`. Allow `libc6` in that check.
