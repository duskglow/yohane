Source: strace
Applies-To: excalibur
Kind: release (decision 30)
Status: drop-build-deps active

# strace

Added for alpha 1 (2026-11-30). strace build-depends on `gcc-multilib` to decode 32-bit processes, and Yohane has no
multilib (libniji is 64-bit only; decision 21). `drop-build-deps` removes it; `debian/rules` already configures with
`--enable-mpers=check`, which builds without the 32-bit personality when the compiler can't target it. The strace64
package is for i386 and isn't built on amd64 anyway.
