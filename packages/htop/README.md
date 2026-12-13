Source: htop
Applies-To: excalibur
Kind: release (decision 30)
Status: restored 2026-12-13 (was: drop-build-deps, 0001 active)

# htop

Added for alpha 1 (2026-11-30), outside the trimmed bootstrap set. Two optional features need libraries Yohane does
not build yet: per-process delay accounting (libnl-3, libnl-genl-3) and the CPU temperature meter (libsensors, from
lm-sensors). `drop-build-deps` removes them and `0001-no-delayacct-sensors.patch` stops `debian/rules` from asking
configure for them. Everything else in htop is unchanged.

Restore both once libnl3 and lm-sensors are built.

## Restored (2026-12-13)

The build dependencies dropped in the bootstrap (`libnl-3-dev`, `libnl-genl-3-dev`, `libsensors-dev`) are in Yohane's archive now, so `drop-build-deps` and `patches/0001-no-delayacct-sensors.patch` are removed and the package builds as in Debian again. That brings back CPU temperatures from lm-sensors and per-process delay accounting through netlink.

**Version.** `3.4.1-5+0yohane1`, which sorts above the `3.4.1-5yohane1` it shipped as (checked with `dpkg --compare-versions`).
