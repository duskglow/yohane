Source: qemu
Applies-To: 1:10.0.13+ds-0+deb13u1
Kind: dependency trim (decision 24)
Status: 0001 + drop-build-deps + build-profiles active (build-host batch, 2026-12-15)

# qemu

QEMU runs Yohane's own image tests, and a Yohane build host needs it (owner, 2026-12-15: dogfood a build host).
Yohane builds the x86 emulators (`qemu-system-x86`, with KVM), `qemu-utils`, the GTK display and the OpenGL display
modules.

**x86 only for now** (owner, 2026-12-15: "Eventually we'll need to support the rest."). The other targets'
firmware (`qemu-system-data`: s390x, PowerPC SLOF and u-boot, HPPA, Alpha PALcode, Arm boot ROMs, ...) is built
with cross compilers for each architecture, and the Arm ones also need a cross C library; Yohane doesn't build
those yet. So 0001 builds only the `i386-softmmu` and `x86_64-softmmu` targets, drops `qemu-system-arm`, `-mips`,
`-ppc`, `-riscv`, `-s390x`, `-sparc` and `-misc` (the `qemu-system` metapackage now pulls in x86 only; the rules
key the whole system build on it, so it stays), and builds only the x86 option ROMs, qboot and the
architecture-neutral data in `qemu-system-data`, with `gcc-x86-64-linux-gnu`, which Yohane has. Restore the
others with their cross compilers.

It's also built without the features whose libraries Yohane doesn't build yet:

- network and cluster storage: Ceph RBD, GlusterFS, iSCSI, NFS, libblkio, persistent memory (PMDK), RDMA
- SPICE (and so the `qemu-system-modules-spice` package), virglrenderer (3D for virtio-gpu), SDL
- smartcard passthrough (libcacard), USB redirection (usbredir), VDE networking, braille (brlapi), the Capstone
  disassembler used for debugging guests
- the PipeWire and JACK audio drivers (PulseAudio, ALSA and OSS stay)
- Xen (`qemu-system-xen`) and the user-mode emulators (`qemu-user`, `qemu-user-static`, `qemu-user-binfmt`)

0001 does this in `debian/control` and `debian/control-in` (which `control` is generated from): each feature's
`# --enable-X` comment, which `debian/extract-config-opts` turns into a configure option, becomes `# --disable-X`, and
the packages above are dropped. The `.install` lists lose the modules those features would have made (SDL, JACK and
PipeWire audio, the virgl GPU devices and `vhost-user-gpu`, braille, USB redirection, smartcard). `drop-build-deps` drops their libraries. `build-profiles` sets Debian's own
`pkg.qemu.use-upstream-vdso`, so the user-mode vdso cross compilers aren't needed (there's no user mode anyway).

0001 also adds `debian/patches/yohane-i386-roms-without-libgcc.patch` (to qemu's `configure`): the x86 option ROMs
are freestanding (`-ffreestanding -nostdlib -m16`) and never link libgcc, but configure's compiler probe links a test
object with `-lgcc`. Yohane's gcc has no 32-bit libgcc (no biarch), so the native compiler with `-m32` failed the
probe and the ROMs were skipped ("config.mak: No such file or directory"). The patch skips that link test for i386.

`build-profiles` set `nocheck` for the first build (+1yohane1): qemu's test suite needs `qemu-system-data` installed, which only existed once that build's own indep half was in. Revision 2 drops `nocheck`; the tests run.

`qemu-system-data` is Yohane's own build (the indep stage), not imported: Debian's would need Debian's unpatched
qemu source in the release next to ours.

Restore each feature with its library. Likely first: SPICE and usbredir (desktop VMs), then the network storage.
