Source: cmake
Applies-To: excalibur
Kind: bootstrap-profile
Status: restored 2026-12-22 (full build with cmake-qt-gui)

# cmake

**Bootstrap only (decision 16).** During the bootstrap, Yohane builds cmake without cmake-qt-gui (pulls Qt 6).
This keeps large build-dependency chains out of the minimal bootstrap set (they were found with
`tools/builddeps`' chain report, `T2.why`).

**How:** built with the Debian build profile(s) `pkg.cmake.nogui` the package already defines.

**Restored in the full pass,** once the system rebuilds itself; Snow Halation ships the full-featured build.

## Rebuild 2 (2026-12-07)

**Done once.** `rebuild` = 2, so this source's binaries are versioned `+0yohane2`. Its earlier build linked a
static library imported from Debian, libcppdap-dev (cppdap): cmake's debugger support links libcppdap.a. That code was compiled against glibc, which Yohane's binaries
must not contain (decision 13). The import tools didn't count static archives as compiled code until 2026-12-07;
Yohane now builds that library itself, and this rebuild links Yohane's copy.

## Restored (2026-12-22)

Removed `pkg.cmake.nogui` from `build-profiles` now that Qt 6 is in the archive; bumped `rebuild` to 3 (`+0yohane3`).
