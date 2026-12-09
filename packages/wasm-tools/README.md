Source: wasm-tools
Applies-To: 1.239.0+ds-10~bpo13+1 (from Debian trixie-backports, for rustc 1.95's WebAssembly targets)
Kind: build-fix
Status: active

# wasm-tools

rustc 1.95 builds the `wasm32-wasip2` target against `wasi-libc`, whose build runs `wasm-tools component embed`.
Trixie has no `wasm-tools`, so Yohane builds Debian's trixie backport, fetched and verified by
`tools/fetchupstream` into the `upstream` suite.

Its build dependencies come from trixie, except for nine Rust crates imported at exact trixie-backports versions.
Four of them are newer versions of crates trixie also ships: `librust-wasm-encoder-dev`, `librust-wasmparser-dev`,
`librust-wast-dev` and `librust-wat-dev` (0.239/1.239 rather than 0.217). Nothing Yohane builds needs the 0.217
versions.

`cmark-gfm` (for the HTML README) is built by Yohane in stage 4, not imported.

- **`0001-debhelper-compat-13.patch`:** builds with debhelper compat 13 instead of 14. Compat 14 needs the
  debhelper from trixie-backports. Yohane builds trixie's debhelper, and importing the backport would change
  debhelper for every build.
- **`indep-root`:** stage4. The Architecture: all `librust-wasm-tools-dev` builds in the same root as the
  architecture-dependent `wasm-tools`.
