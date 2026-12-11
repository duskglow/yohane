Source: wasi-libc
Applies-To: 0.0~git20260129.ec0effd-3 (from snapshot.debian.org, for rustc 1.95's WebAssembly targets)
Kind: build-fix
Status: active

# wasi-libc

The C library for WebAssembly System Interface targets. rustc 1.95's `libstd-rust-dev-wasm32` and LLVM's
`libc++-*-dev-wasm32` packages depend on it. Trixie's version is too old for rustc 1.95, so Yohane builds
`0.0~git20260129.ec0effd-3`, fetched and verified by `tools/fetchupstream --snapshot` into the `upstream` suite.
The source is unchanged.

- **`indep-root`:** stage4. wasi-libc is Architecture: all only, and its build needs `clang-21`, `lld-21`,
  `libclang-rt-21-dev-wasm32` (LLVM 21's own Architecture: all build) and `wasm-tools`, which only the stage 4 root
  has.
