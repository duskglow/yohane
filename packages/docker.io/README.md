Source: docker.io
Applies-To: 26.1.5+dfsg1-9+deb13u1
Kind: build-fix
Status: active

# docker.io

Docker's sysvinit script (`debian/docker.io.docker.init`) runs `cgroupfs_mount` before it starts `dockerd`. That
function comes from `cgroupfs-mount` and sets up the old cgroup v1 layout: a tmpfs on `/sys/fs/cgroup` if nothing
is mounted there, then one v1 hierarchy per controller listed in `/proc/cgroups`. Debian never runs it, because
systemd starts Docker there.

Since the 9 December update, Yohane's `initscripts` mounts cgroup v2 on `/sys/fs/cgroup` at boot (see
`packages/sysvinit`). The script then mounts v1 hierarchies *inside* the v2 tree, which takes those controllers
away from v2. On a booted alpha 2.1 system with the 12-11 release:

- the mounts for `cpuset` and `memory` fail on the console with `Unknown subsys name` (Debian's 6.12 kernel has no
  v1 support for those two); every other controller (cpu, cpuacct, blkio, devices, freezer, net_cls, perf_event,
  net_prio, hugetlb, pids, rdma, misc) is mounted as v1;
- `/sys/fs/cgroup/cgroup.controllers` is left with `cpuset memory`;
- `docker info` reports no cpu quota, period or shares support and no io limits; `docker run --cpus 0.5` is
  refused ("NanoCPUs can not be set"); `--pids-limit` is silently discarded. Memory limits still work.

- **`0001-init-cgroup2.patch`:** `cgroupfs_mount` returns at once when `/sys/fs/cgroup` is already a cgroup2 mount
  (`stat -f -c %T` is `cgroup2fs`). Docker then uses cgroup v2 with all its controllers. Without a v2 mount (a
  system not rebooted since the 9 December update) the script behaves as before.

Reported by an alpha 2.1 user, 11 December 2026. The patched source is `26.1.5+dfsg1-9+deb13u1+1yohane1`
(decision 41): above our unpatched `+0yohane1` build and Debian's version, below a later Debian update such as
`+deb13u2`. Systems that already ran the old script keep its v1 mounts until they reboot.
