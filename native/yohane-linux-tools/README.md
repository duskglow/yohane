# yohane-linux-tools

The kernel's user-space tools, built by Yohane from Debian's own `linux` source: `linux-perf`, `bpftool`,
`linux-cpupower` (with `libcpupower1` and `libcpupower-dev`), `usbip` and `rtla`. Owner, 2026-12-15: a Yohane build
host (shared with libniji, whose gates use perf), and a separate tools-only source rather than touching the
kernel.

**Why a separate source.** The kernel itself (`linux-signed-amd64`) and its headers, `linux-kbuild` and
`linux-libc-dev` (from `linux`) are imported unchanged: the kernel doesn't use the C library, and Yohane leaves
the kernel alone (owner: a very high bar). The tools do use the C library, so Yohane builds them. But perf's
build dependencies need `gcc-multilib`, which Yohane doesn't have (gcc is built without biarch), and any change to
`linux` itself would give it a second version next to the imported one, or mean rebuilding the headers that must
match Debian's signed kernel. So the tools come from their own source, from the same verified tarball.

**How.** `build.sh LINUXVERSION YOHANEVERSION` fetches and verifies Debian's `linux` source (`tools/getsource`),
unpacks it, runs `mksrc.py` and repacks it as `yohane-linux-tools` with the same `orig.tar.xz`. `mksrc.py` changes
only `debian/control` (source name, maintainer, only the seven packages above, no `gcc-multilib`) and adds a
changelog entry; Debian's patches and rules stay as they are (they build a package only when `debian/control`
lists it). It builds in the stage 4 root with Debian's own tools-only profiles: `pkg.linux.nokernel`,
`pkg.linux.nometa`, `pkg.linux.nosource`, `pkg.linux.nokerneldbg` and `nodoc`. Without gcc-multilib, perf has no
32-bit `perf-read-vdso32` helper (perf skips it on its own).

**Versions.** `<Debian's linux version>+1yohane<N>`, e.g. `6.12.121-1+1yohane1`: above a `+0yohane` rebuild of the
same version, below Debian's next update (checked with `dpkg --compare-versions`). bpftool and usbip carry their own
version prefixes, as in Debian. Rebuild when the imported kernel moves to a new version.

Not built here: `linux-kbuild` (stays Debian's, to match the imported headers), `hyperv-daemons`, `intel-sdsi`.
