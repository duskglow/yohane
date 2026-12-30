# gf-complete

## Dropped build dependency (`qemu-user-static`)

`gf-complete` lists `qemu-user-static` in `Build-Depends`, which Yohane's
`qemu` package does not build. Dropping `qemu-user-static` via
`drop-build-deps` allows `gf-complete` to build natively on `amd64`.
