Source: gcc-14
Applies-To: 14.2.0-19
Kind: build-fix (0001); bootstrap (planned trims)
Status: 0001 and 0002 active

# gcc-14

## 0001: no multilib

**Problem.** On amd64, Debian builds gcc with 32-bit (`-m32`) and x32 (`-mx32`) multilib: extra runtime libraries
(`lib32gcc-s1`, `libx32stdc++6`, ...) and a test-suite pass per configuration. That needs glibc's 32-bit and x32
libraries (`libc6-dev-i386`, `libc6-dev-x32`), and gcc also build-depends on `libc6-dbg`. libniji is 64-bit only, has
no debug-symbol package, and Yohane doesn't ship multilib (design, section 1), so in stage 1 the build dependencies
couldn't be installed (2026-11-16).

**Change.** `0001-no-multilib.patch`:
- removes `g++-multilib`, `libc6-dev-i386`, `libc6-dev-x32`, `lib32gcc-s1`, `libx32gcc-s1`, `lib32z1-dev` and
  `libc6-dbg` from `debian/control`;
- turns multilib off by default in `debian/rules.defs` (the packaging's own `biarch` switch; `DEB_BUILD_OPTIONS=lang=biarch`
  turns it back on).

gcc then builds only 64-bit runtime libraries, and its test suite runs once instead of three times. The stage 0
baseline (glibc, with multilib) took 8 h 14 min, much of it in the `-m32` test configuration.

**Permanent,** not only for the bootstrap: there is no 32-bit C library to build against.

## Bootstrap trims (planned, decision 16)

During the bootstrap, Yohane builds gcc-14 without the Ada, D and Rust front ends and the GPU offload compilers: a
C/C++-only bootstrap compiler (they pull LLVM 19, rustc, OCaml). This keeps large build-dependency chains out of the
minimal bootstrap set (found with `tools/builddeps`' chain report, `T2.why`). Stage 1 doesn't need it, because its
build environment still installs Devuan's binaries; the patch is written when stage 2 needs it.

**How:** a patch removes `gnat-14`, `gnat-13`, `gdc-14`, `cargo`, `nvptx-tools`, `amdgcn-tools-19` from `debian/control`
and disables what needs them.

**Restored in the full pass,** once the system rebuilds itself; Snow Halation ships the full-featured build.

## Stage 2: dropped build dependencies (g++-multilib lib32gcc-s1 lib32z1-dev libc6-dev-i386 libc6-dev-x32 libx32gcc-s1 locales-all)

Yohane is amd64-only: libniji has no 32-bit or x32 libc, so gcc-14 is built without biarch (stage 1's build already produced no lib32/libx32 packages). locales-all comes from glibc, which Yohane does not build; libniji provides no locales-all.

Found by stage 2, whose build root holds only Yohane's archive (design section 4): stage 1 could still install these from Devuan.

**Correction (2026-11-25):** the six multilib names above were taken from Devuan's .dsc. `0001-no-multilib.patch`
already removes them from `debian/control`, so trimcontrol found nothing to drop and failed. `drop-build-deps` now
lists only `locales-all` from this section.

## 0002: bootstrap languages (the planned trims, written 2026-11-25)

**Problem.** The drop list removes `gnat-14`, `gnat-13`, `gdc-14`, `cargo`, `nvptx-tools` and `amdgcn-tools-19`, but
the packaging still enabled Ada, D, Rust and the GPU offload compilers, so the indep build stopped in configure
("GNAT is required to build ada"). Stage 1 never applied the drop list, so it built them with Devuan's compilers.

**Change.** `0002-bootstrap-languages.patch` defaults the packaging's own `WITHOUT_LANG` switch to
`ada,d,rust,nvptx,gcn` in `debian/rules.defs`. C, C++, Fortran, Go and Modula-2 are still built.
`WITHOUT_LANG=` (empty) or `DEB_BUILD_OPTIONS=lang=...` restores the full set once the dropped compilers exist.

## 0003: no fixincludes (2026-11-27)

**Problem.** When gcc builds, fixincludes scans the C library's headers with text heuristics and writes "fixed"
copies into `include-fixed/`, and the in-tree compiler uses those copies in place of `/usr/include`. Against libniji's
headers it rewrote `stdio.h`, `wchar.h`, `stdlib.h`, `unistd.h`, `pthread.h`, `malloc.h` and `string.h` (it rewrites
stock glibc's `pthread.h` too). The rewritten `stdio.h` broke `va_list` (libgomp's `plugin-gcn.c` failed), and
libstdc++'s configure decided there is no C99 stdio, which would have taken `std::snprintf`, `std::vsnprintf` and
floating-point `std::to_string` out of every C++ build.

**Change.** `0003-disable-fixincludes.patch` adds `--disable-fixincludes` to `CONFARGS` in `debian/rules2`. Arch and
Void configure gcc this way, and gcc does it itself for musl targets. Debian already deletes `include-fixed` from its
packages, so the packages don't change; only the build compiler stops seeing rewritten headers.

**Permanent.** This is libniji's owner's decision (coord 2026-11-27T0017Z: "Fix what we are responsible for, disable
what needs to be disabled"). libniji also changes its headers so that fixincludes leaves them alone (story
HEADERS-STAGE2-GAPS-I), and adds a fixincludes check to its header probes.

**Check:** the build log has no `Applying ... to <header>` lines from fixincludes, and libstdc++'s configure says
`checking for ISO C99 support in <stdio.h> for C++11... yes`.

## 0004: build as Debian on a Debian derivative (default PIE) (2026-11-29)

**Problem.** `debian/rules.defs` sets `distribution` from `lsb_release -is`, and turns on `--enable-default-pie` (plus a
few minor, Debian- or Ubuntu-only choices) only when that is `Debian` or `Ubuntu`. In Yohane's build roots it says
`Devuan`, so Yohane's gcc-14 was configured without default PIE: `__pie__` was undefined, and every package built with
it from stage 2 on was non-PIE. Found when stage 3's llvm-toolchain-19 couldn't link stage 2's `libffi.a`
(`R_X86_64_32S` in `prep_cif.o`; Devuan's has none). Devuan never meets this: it ships Debian's gcc binaries.

**Change.** `0004-debian-derivatives-as-debian.patch`: when `dpkg-vendor --derives-from Debian` (and not Ubuntu), set
`distribution := Debian`. The release codename needs nothing: `excalibur` is in none of the old-release lists, so it is
treated like trixie.

**Permanent.** Yohane builds its own toolchain, so this stays.

**Check:** `gcc -v` shows `--enable-default-pie`, and `echo | gcc -dM -E - | grep __pie__` prints `#define __pie__ 2`.
