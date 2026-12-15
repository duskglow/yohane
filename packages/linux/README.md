Source: linux
Applies-To: 6.12.121-1
Kind: build-profile
Status: build-profiles active (build-host batch, 2026-12-15)

# linux

The kernel itself is imported: it doesn't use the C library. Its tools do, so Yohane builds them from the same
source: `linux-perf` (which libniji's gates use, owner 2026-12-15: a Yohane build host shared with libniji),
`bpftool`, `linux-cpupower` and `libcpupower1`, `usbip`, `rtla`, `hyperv-daemons`, `intel-sdsi` and
`linux-kbuild` (the kernel's build helpers, which out-of-tree modules use; ours replaces the imported, glibc-linked
one).

`build-profiles` sets Debian's own profiles for a tools-only build: `pkg.linux.nokernel` (no kernel images),
`pkg.linux.nometa`, `pkg.linux.nosource`, `pkg.linux.nokerneldbg` and `nodoc`. Nothing is patched, so the source
version stays the imported kernel's and the binaries get the usual `+0yohane1`.
