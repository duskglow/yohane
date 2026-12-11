Source: rustc
Applies-To: 1.95.0+dfsg1-2 (from Debian sid, decisions 31 and 32)
Kind: bootstrap note
Status: 0001 active

# rustc

## rustc 1.95.0 (2026-11-30)

libniji's source package needs rustc 1.95.0 or newer (decision 31), and trixie has 1.85.1, so Yohane builds
Debian sid's `rustc 1.95.0+dfsg1-2`, fetched and verified by `tools/fetchupstream` into the `upstream` suite. It
builds against LLVM 21 (`llvm-toolchain-21 1:21.1.8-15`, also from sid).

Each rustc builds from the release before it (1.94), and Yohane had 1.85, so it is bootstrapped from a seed
(decision 32), the way Debian brings up a new architecture:

- **Stage 3** builds `1.95.0+dfsg1-2~ystage0`: Debian's source with an `orig-stage0` tarball holding upstream's
  rustc 1.94.0 for amd64, made by Debian's own `debian/make_orig-stage0_tarball.sh` (every file checked against the
  SHA256 in `src/stage0`, which is part of Debian's signed source), and with the rustc/cargo build dependencies
  marked `[!amd64]` as that script instructs. It sorts below the real version.
- **Stage 4** builds the unmodified `1.95.0+dfsg1-2` with stage 3's rustc 1.95. That is what the release ships;
  the seed never does.

In stage 3, `stage3-self-repo` takes LLVM 21 from the stage 3 archive: stage 2 never built it. The docs build
dependency `node-fortawesome-fontawesome-free` (Architecture: all, not needed by 1.85) is imported from trixie.

## Architecture: all packages (2026-12-03)

Stage 4 builds only the architecture-dependent packages. The Architecture: all ones (`rust-src`, `rust-gdb`,
`rust-lldb`, `rust-all`, `libstd-rust-dev-wasm32`) come from the indep stage, which normally builds in the stage 1
root; for 1.85 it did. Building them runs the compiler bootstrap, and for 1.95 that needs rustc 1.94 or newer and
LLVM 21, which only stages 3 and 4 have. `indep-root` makes `tools/buildone` build them in the stage 4 root
instead (owner, 2026-12-03), still once, at the source version `1.95.0+dfsg1-2yohane1`.

Until 2026-12-11 an `indep-profiles` file built them with Debian's `nowasm` profile (owner, 2026-12-03), leaving
out `libstd-rust-dev-wasm32`: it needs `wasi-libc 0.0~git20260129.ec0effd`, which needs `libclang-rt-21-dev-wasm32`
from LLVM 21's Architecture: all packages and `wasm-tools`. With that chain built (`packages/wasi-libc`,
`packages/wasm-tools`, design section 12), `indep-profiles` is gone and both halves were rebuilt at
`1.95.0+dfsg1-2+1yohane1` (decision 41's form; it sorts above the earlier `1.95.0+dfsg1-2yohane1` builds).

## 0001: cargo accepts trixie's libgit2 (2026-12-01)

**Problem.** rustc 1.95 builds cargo too, and cargo's vendored `libgit2-sys 0.18.3` asks pkg-config for libgit2
1.9.2 or newer. Trixie has 1.9.0 (`1.9.0+ds-2+deb13u1`), so the probe fails, the build script falls back to the
bundled libgit2, which Debian's source removes, and it panics (`build.rs` "No such file or directory"). Sid has
1.9.7, which is why Debian's own sid build doesn't hit it.

**Fix.** Debian's trixie backport of rustc (`1.97.1+dfsg1-1~bpo13+1`, and the same for 1.95) carries
`debian/patches/vendor/libgit2-sys-relax-libgit2-dependency.patch`, which lowers the bound to 1.9.0 ("the changes are
not required for cargo"). 0001 is that patch, unchanged. Debian's `debian/rules` already drops the checksums of
patched vendored crates, so cargo accepts the edit. The source version becomes `...yohane1`.

## Retired: rustc 1.85.1 without the profiler runtime (2026-11-24)

`1.85/drop-build-deps` and `1.85/patches/0001-no-profiler-runtime.patch` built trixie's 1.85.1 without
`libclang-rt-19-dev` (Debian's depended on `libc6-i386`, decision 21). They stay here for the record; `tools/buildone`
only reads `packages/rustc/patches` and `packages/rustc/drop-build-deps`, so 1.95 builds without them.
