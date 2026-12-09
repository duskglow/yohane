Source: sysvinit
Applies-To: 3.14-4devuan1
Kind: feature
Status: active

# sysvinit

Devuan's `initscripts` mounts `/proc`, `/sys`, pstore and efivarfs at boot, but no cgroup filesystem. On stock
Devuan, elogind or `cgroupfs-mount` mounts one later, if either is installed. A Yohane system has neither by default,
so `/sys/fs/cgroup` stayed empty. Container runtimes (Docker, Podman, LXC), elogind and per-service resource
limits all expect the cgroup v2 hierarchy there.

- **`0001-mountkernfs-cgroup2.patch`:** `mountkernfs.sh` (rcS, before anything else starts) mounts the unified
  cgroup hierarchy (cgroup v2) on `/sys/fs/cgroup` with `nosuid,nodev,noexec,nsdelegate`, the same options
  systemd distributions use. It goes through `domount`, like the other kernel filesystems, so an `/etc/fstab`
  entry for `/sys/fs/cgroup` still sets the options, and an existing mount is left alone. Only v2 is mounted.
  Debian's `cgroupfs-mount` (v1 hierarchies) isn't in the archive and isn't needed alongside it.

Reported by an alpha 2.1 user, 9 December 2026. The patched source is version `3.14-4devuan1+1yohane1`
(decision 41). It sorts above both Devuan's `3.14-4devuan1` and our earlier unpatched build
`3.14-4devuan1+0yohane1`, so `apt upgrade` brings the fix to existing installs as well as new images.

The first patched build used the old form `3.14-4devuan1yohane1`. Only its Architecture: all packages
(`initscripts`, `sysv-rc`, which carry the fix) reached the release. Its amd64 build sorted below the unpatched
`+0yohane1` build, so reprepro skipped it without an error. That is the bug decision 41 fixes.
