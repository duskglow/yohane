Source: python3.13
Applies-To: excalibur
Kind: bootstrap (profile active, tk patch planned); build-fix 0001 dropped
Status: profile active (nobluetooth); locales-all trim active; xvfb tests restored 2026-12-13

# python3.13

**Bootstrap only (decision 16).** During the bootstrap, Yohane builds python3.13 without Bluetooth sockets (pulls bluez and through it about 200 sources) and tkinter (pulls Tk and X).
This keeps large build-dependency chains out of the minimal bootstrap set (they were found with
`tools/builddeps`' chain report, `T2.why`).

**How:** built with the Debian build profile(s) `pkg.python3.13.nobluetooth` the package already defines; a patch removes `tk-dev`, `blt-dev` from `debian/control` and disables what needs them.

**Restored in the full pass,** once the system rebuilds itself; Snow Halation ships the full-featured build.

## 0001: no valgrind (dropped 2026-11-22)

**Problem.** python3.13 build-depends on `valgrind-if-available`, which on amd64 is `valgrind`, and Debian's
`valgrind` depends on glibc's debug-symbols package `libc6-dbg`. libniji has no `libc6-dbg`, so in stage 1 the build
dependencies couldn't be installed (2026-11-16).

**Change.** `0001-no-valgrind.patch` removes `valgrind-if-available` from `debian/control` and `debian/control.in`.
`debian/rules` only passes `--with-valgrind` when valgrind is installed, so Python builds without its Valgrind
annotations (they only make Valgrind runs quieter; nothing else changes).

**Restored** 2026-11-22. libniji ships `libc6-dbg` (duskglow/libniji#13, closed on `snapshot-2026-11-21.7`), and
stage 1 build roots offer it from a local repository (tools/niji-swap.sh, step 2b), so `valgrind` installs as a
build dependency and the patch is gone.

## T2 trim (2026-11-24): the tkinter/IDLE tests that need an X server

**Bootstrap only (decisions 16 and 24).** Yohane builds python3.13 without the tkinter/IDLE tests that need an X server, because xvfb pulls in the X server and Mesa. Found with
`tools/builddeps` and the min-cut analysis of 2026-11-24: T2 went from 833 sources to 269 with this batch.

**How:** `drop-build-deps` lists `xvfb`; `tools/buildone` removes them from `debian/control` with `tools/trimcontrol`. The binary packages that need them may then fail to build; if so, a patch under `patches/` drops them from `debian/control` too, and this section says which.

**Restore** in the full pass, or when a package Yohane ships needs it: remove those names from `drop-build-deps`.

**Patch for the xvfb drop (2026-11-29).** Dropping `xvfb` from `debian/control` alone left `debian/rules` calling
`xvfb-run` for the three test runs (debug, static, shared). The command didn't exist (exit 127), so no test ran and the
check step stopped on the missing `test_results`. `patches/0001-tests-without-xvfb.patch` runs `./run_tests`
directly; with no display, the tkinter/IDLE tests skip themselves. Restore with xvfb: delete the patch.

## Stage 2: dropped build dependencies (locales-all)

locales-all comes from glibc, which Yohane does not build; libniji provides no locales-all. It serves locale tests.

Found by stage 2, whose build root holds only Yohane's archive (design section 4): stage 1 could still install these from Devuan.

## Restored: tkinter (2026-12-13)

`tk-dev` and `blt-dev` are in Yohane's archive now, so they're removed from `drop-build-deps`, and python3.13 builds
tkinter again: `python3.13-tk` gets a working `_tkinter`, and IDLE (`idle-python3.13`, `idle`) runs. Still dropped,
for the tests only: `xvfb` (waits on mesa) and `locales-all`, with the patch that goes with them
(`0001-tests-without-xvfb.patch`). Bluetooth sockets stay off (`pkg.python3.13.nobluetooth`): bluez isn't built.

**Version.** Still patched, so `3.13.5-2+deb13u5+1yohane1`, which sorts above the `3.13.5-2+deb13u5yohane1` it shipped
as and below Debian's next `+deb13u6` (checked with `dpkg --compare-versions`).

## X server tests restored (2026-12-13)

`xvfb` is in the archive now, so it's removed from `drop-build-deps` and `0001-tests-without-xvfb.patch` goes: the
tkinter and IDLE tests run with an X server again. `locales-all` stays dropped: it comes from glibc, and libniji
provides locales its own way. Still patched (the trim), so `revision` 2: `3.13.5-2+deb13u5+1yohane2`, checked with
`dpkg --compare-versions`.

## Partly restored (2026-12-24): Bluetooth socket support back

Removed `pkg.python3.13.nobluetooth` from `build-profiles` at `revision` 3.
