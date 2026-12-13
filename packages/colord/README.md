Source: colord
Applies-To: 1.4.7-3devuan1
Kind: build-fix
Status: 0001 active

# colord

The colour management daemon, needed by GTK 4 (and later the desktop). Yohane builds it in batch 5 (2026-12-13).

## 0001: `udev.pc` from `systemd-dev`; rules in `/lib/udev`

**Problem.** colord's meson build looks up `udev.pc` to know where to install its udev rules (the permissions for
colour-calibration devices). Debian's colord build-depends on `systemd-dev`, which ships `udev.pc`. Devuan's merge
(`1.4.7-3devuan1`) dropped it, and eudev ships only `eudev.pc`, so meson stops:

```
../meson.build:126:9: ERROR: Dependency "udev" not found, tried pkgconfig
```

**Change.** `0001-udev-pc-from-systemd-dev.patch` adds `systemd-dev [linux-any]` back to the build
dependencies, as in Debian. `systemd-dev` only carries pkg-config files and paths; the built packages don't depend on
it. `systemd-dev`'s `udev.pc` points at `/usr/lib/udev`, but Devuan's colord ships its two rules files in
`/lib/udev/rules.d`, so the patch's `debian/rules` hook moves them there after the install step, and the
package has Devuan's layout. (On a merged-/usr system both are the same directory; keeping Devuan's paths
avoids files moving between the two in a later upgrade, which dpkg handles badly.) (The alternative, `-Dudev_rules=false`, would lose those rules.)

**Version.** Patched, so `1.4.7-3devuan1+1yohane1` (decision 41), checked with `dpkg --compare-versions`: above
`1.4.7-3devuan1`, below `1.4.7-3devuan2` and `1.4.7-4`.

**Revision 2 (2026-12-13).** The `debian/rules` hook first ran for the `Architecture: any` build only; the indep
build (`colord-data` and friends, built by Yohane because the source is patched) installs the rules too and stopped at
`dh_missing`. The hook now runs for both: `1.4.7-3devuan1+1yohane2`, checked with `dpkg --compare-versions`.
