Source: llvm-toolchain-21
Applies-To: 1:21.1.8-15 (from Debian sid, for rustc 1.95; decision 31)
Kind: build-fix
Status: active

# llvm-toolchain-21

rustc 1.95.0 builds against LLVM 21, which trixie doesn't have, so Yohane builds Debian sid's
`llvm-toolchain-21 1:21.1.8-15`, fetched and verified by `tools/fetchupstream` into the `upstream` suite. The same
changes as `packages/llvm-toolchain-19`, plus the newer build dependencies 21 lists unconditionally:

- **`drop-build-deps`:**
  - `g++-multilib`: no 32-bit C library (decision 21); compiler-rt builds the x86_64 runtimes only.
  - `llvm-spirv-21`, `spirv-tools`, `wasi-libc`, `hello`: GPU (SPIR-V) and WebAssembly targets. Each is listed as
    "X | hello", so whole groups go; `debian/rules` detects llvm-spirv and builds without it.
  - `mingw-w64-common`: only for the Windows compiler-rt, built only with the `-dev-win` packages, which are
    Architecture: all and not part of Yohane's arch-specific builds.
  - `lld`: `debian/rules` links with lld only when it is installed (`LLD_INSTALLED`), else with the default linker.
  - `libc++1`, `libc++abi1`, `libomp5`, `llvm-libunwind1`, `libllvm22`: runtime libraries of Debian's newest LLVM
    (22), which Yohane doesn't build; LLVM 21 builds its own.
- **`0001-no-wasm-libcxx.patch`:** sets `LIBCXX_WASM_ENABLE=no` in `debian/rules` (its preconfigure step otherwise
  stops: "Could not find wasi-libc on the system") and removes `libc++-21-dev-wasm32` and `libc++abi-21-dev-wasm32`
  from `debian/control`.

- **`0002-lld-only-if-installed.patch`:** `LLD_INSTALLED` ended in `; echo yes`, so it was "yes" whether or not
  lld was installed, and with `lld` dropped the build passed `-DLLVM_USE_LINKER=lld` and stopped ("cannot find
  'ld'"). It now checks dpkg's status, and without lld amd64 joins `BINUTILS_ARCHS`, so it links with binutils'
  BFD linker (the rules otherwise stop: "unknown build linker for architecture amd64"). (Debian always has lld, so
  neither shows there.)

- **`stage3-self-repo`:** stage 3 takes libffi from the stage 3 archive (as for `llvm-toolchain-19`). The offload
  host plugin, `libomptarget.so`, links `libffi.a`, and stage 2 built it without PIC (stage 2's gcc lacked default
  PIE), so the link stopped: "relocation R_X86_64_32S against symbol `ffi_type_float' can not be used when making
  a shared object". Stage 4 builds from stage 3 alone and ignores the file.

Restore each when Yohane builds what it needs.

- **`0003-no-win-compiler-rt.patch`** (2026-12-08, revision 2; revision 3 on 2026-12-09): removes
  `libclang-rt-21-dev-win` from `debian/control` and, since revision 3, from `debian/control.in`. `debian/rules`
  regenerates `debian/control` from `control.in` during the build, so revision 2's Architecture: all build still
  tried the mingw build and failed (`stdlib.h` not found). It's built with the mingw-w64 cross compilers (dropped above), and `debian/rules` builds the
  mingw compiler-rt only when that package is listed. Without it, the Architecture: all build can make the
  WebAssembly runtimes `libclang-rt-21-dev-wasm32` and `-wasm64`, the first step of rustc's wasm chain (design
  section 12; `wasi-libc` needs them).
- **`indep-root`** = `stage4`: the Architecture: all packages build in the stage 4 root, which has LLVM 21's build
  dependencies, as rustc's do.

## WebAssembly back (2026-12-11, revision 4)

Yohane builds `wasi-libc` now (batch 5's wasm chain), so this source builds its WebAssembly parts again:

- **`0001-no-wasm-libcxx.patch` is gone**, and `wasi-libc` is no longer in `drop-build-deps` (its group is now
  `wasi-libc` alone, since `hello` stays dropped). The `libc++-21-dev-wasm32` and `libc++abi-21-dev-wasm32` packages
  are back: C++ for `wasm32-wasi`.
- **`0004-wasm-runtime-links.patch`:** Debian's `libclang-rt-21-dev-wasm32` ships only
  `lib/wasi/libclang_rt.builtins-wasm32.a`, the path clang uses for `--target=wasm32-wasi`. For `wasm32-wasip1`,
  `wasm32-wasip2` and `wasm32-unknown-unknown` (Rust's `cc` crate uses these names) clang looks in a per-target
  directory, `lib/<target>/libclang_rt.builtins.a`, and the link stops (`cannot open
  .../wasm32-unknown-wasip1/libclang_rt.builtins.a`). The patch adds `.links.in` files for the wasm32 and wasm64
  packages that link each per-target name to the one library. Found in a VM test on 2026-12-11; Debian has the same
  gap.
