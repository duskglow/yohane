Source: htop
Applies-To: excalibur
Kind: release (decision 30)
Status: drop-build-deps, 0001 active

# htop

Added for alpha 1 (2026-11-30), outside the trimmed bootstrap set. Two optional features need libraries Yohane does
not build yet: per-process delay accounting (libnl-3, libnl-genl-3) and the CPU temperature meter (libsensors, from
lm-sensors). `drop-build-deps` removes them and `0001-no-delayacct-sensors.patch` stops `debian/rules` from asking
configure for them. Everything else in htop is unchanged.

Restore both once libnl3 and lm-sensors are built.
