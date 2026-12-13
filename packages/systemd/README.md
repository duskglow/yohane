Source: systemd
Applies-To: excalibur
Kind: bootstrap-profile
Status: restored 2026-12-13 (was: active)

# systemd

**Bootstrap only (decision 16).** During the bootstrap, Yohane builds systemd without BPF, cryptsetup, fido2, qrencode, xen and other optional integrations (pulls LLVM/clang, the kernel tools, xen).
This keeps large build-dependency chains out of the minimal bootstrap set (they were found with
`tools/builddeps`' chain report, `T2.why`).

**How:** built with the Debian build profile(s) `stage1` the package already defines.

**Restored in the full pass,** once the system rebuilds itself; Snow Halation ships the full-featured build.

## Stage 2: dropped build dependencies (rsync)

Listed as "rsync | meson (>= 1.3.0~)". sbuild installs only the first alternative, and rsync is not in Yohane's build set; meson is. Dropping rsync leaves meson.

Found by stage 2, whose build root holds only Yohane's archive (design section 4): stage 1 could still install these from Devuan.

## Restored (2026-12-13)

The build dependencies dropped in the bootstrap (`rsync`) are in Yohane's archive now, so `drop-build-deps` is removed and the package builds as in Debian again. That brings back the build as in Debian (rsync is only used by the build); the packages are the same.

**Version.** `257.13-1~deb13u1+0yohane1`, which sorts above the `257.13-1~deb13u1yohane1` it shipped as (checked with `dpkg --compare-versions`).

**Version, corrected (2026-12-13).** The restore above first built `257.13-1~deb13u1+0yohane1`. Its `Architecture: all` packages, built in the indep stage, carry the source version unchanged, so they came out as plain `257.13-1~deb13u1`, which sorts below the `257.13-1~deb13u1yohane1` builds that shipped, and the archive kept the old ones. `keep-plus1` (decision 43) keeps the source in the `+1` series instead: `257.13-1~deb13u1+1yohane1` for every package built from it, checked with `dpkg --compare-versions` against the shipped builds and Debian's next revision.
