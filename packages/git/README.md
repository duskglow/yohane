Source: git
Applies-To: excalibur
Kind: bootstrap
Status: restored 2026-12-13 (was: active)

# git

## T2 trim (2026-11-24): git-svn

**Bootstrap only (decisions 16 and 24).** Yohane builds git without git-svn, because it pulls in Subversion and through it serf, KWallet and Qt. Found with
`tools/builddeps` and the min-cut analysis of 2026-11-24: T2 went from 833 sources to 269 with this batch.

**How:** `drop-build-deps` lists `libsvn-perl`, `subversion`; `tools/buildone` removes them from `debian/control` with `tools/trimcontrol`. The binary packages that need them may then fail to build; if so, a patch under `patches/` drops them from `debian/control` too, and this section says which.

**Restore** in the full pass, or when a package Yohane ships needs it: remove those names from `drop-build-deps`.

## Restored (2026-12-13)

The build dependencies dropped in the bootstrap (`libsvn-perl`, `subversion`) are in Yohane's archive now, so `drop-build-deps` is removed and the package builds as in Debian again. That brings back `git svn` (the `git-svn` package) for working with Subversion repositories.

**Version.** `1:2.47.3-0+deb13u1+0yohane1`, which sorts above the `1:2.47.3-0+deb13u1yohane1` it shipped as (checked with `dpkg --compare-versions`).
