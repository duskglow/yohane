Source: colord
Applies-To: 1.4.7-3devuan1
Kind: build-fix
Status: 0001 active

# colord

The colour management daemon, needed by GTK 4 (and later the desktop). Yohane builds it in batch 5 (2026-12-13).

## 0001: build-depend on `systemd-dev` for `udev.pc`

**Problem.** colord's meson build looks up `udev.pc` to know where to install its udev rules (the permissions for
colour-calibration devices). Debian's colord build-depends on `systemd-dev`, which ships `udev.pc`. Devuan's merge
(`1.4.7-3devuan1`) dropped it, and eudev ships only `eudev.pc`, so meson stops:

```
../meson.build:126:9: ERROR: Dependency "udev" not found, tried pkgconfig
```

**Change.** `0001-control-systemd-dev-for-udev-pc.patch` adds `systemd-dev [linux-any]` back to the build
dependencies, as in Debian. `systemd-dev` only carries pkg-config files and paths; the built packages don't depend on
it, and the udev rules are installed as in Debian. (The alternative, `-Dudev_rules=false`, would lose those rules.)

**Version.** Patched, so `1.4.7-3devuan1+1yohane1` (decision 41), checked with `dpkg --compare-versions`: above
`1.4.7-3devuan1`, below `1.4.7-3devuan2` and `1.4.7-4`.
