Source: python-cryptography
Applies-To: 43.0.0-3+deb13u1
Kind: build-fix
Status: active

# python-cryptography

## Rebuild 2 (2026-12-11)

**Done once.** `rebuild` = 2, so this source's binaries are versioned `+0yohane2`. Its earlier build (2026-11-30)
compiled its Rust code with rustc 1.85. The release has shipped rustc 1.95 since 2026-12-03, and design section 12
asks that everything compiling Rust be rebuilt and tested with it, so that a rebuild for a later fix doesn't meet a
compiler change for the first time. Done together with the WebAssembly chain (`packages/wasi-libc`,
`packages/rustc`).
