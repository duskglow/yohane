Source: strace
Applies-To: excalibur
Kind: release (decision 30)
Status: drop-build-deps active

# strace

Added for alpha 1 (2026-11-30). strace build-depends on `gcc-multilib` to decode 32-bit processes, and Yohane has no
multilib (libniji is 64-bit only; decision 21). `drop-build-deps` removes it; `debian/rules` already configures with
`--enable-mpers=check`, which builds without the 32-bit personality when the compiler can't target it. The strace64
package is for i386 and isn't built on amd64 anyway.

It also build-depends on `libbluetooth-dev` (from BlueZ, which Yohane doesn't build yet), used only to decode
Bluetooth socket addresses; configure finds it automatically and does without. `drop-build-deps` removes it too, so
this strace prints Bluetooth addresses undecoded. Restore it when BlueZ is built.

## Rebuild 2 (2026-12-07)

**Done once.** `rebuild` = 2, so this source's binaries are versioned `+0yohane2`. Its earlier build linked a
static library imported from Debian, libiberty-dev (libiberty): strace's stack-trace demangling links libiberty.a. That code was compiled against glibc, which Yohane's binaries
must not contain (decision 13). The import tools didn't count static archives as compiled code until 2026-12-07;
Yohane now builds that library itself, and this rebuild links Yohane's copy.

## Partly restored (2026-12-24): Bluetooth ioctl decoding back

Removed `libbluetooth-dev` from `drop-build-deps`; only `gcc-multilib` remains trimmed (`6.13+ds-1+1yohane1`).
