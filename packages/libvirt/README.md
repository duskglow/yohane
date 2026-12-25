Source: libvirt
Applies-To: 11.3.0-3+deb13u3
Kind: dependency trim (decision 24)
Status: active

# libvirt

## Without Ceph, GlusterFS, Xen, Wireshark, and libiscsi (2026-12-24)

Yohane builds libvirt with full QEMU/KVM, LXC, VirtualBox, networking, nwfilter,
sanlock, numad, augeas, and local/LVM/iSCSI/multipath/SCSI/ZFS storage support,
while trimming five optional drivers whose external stacks are not built yet:
Ceph (RBD), GlusterFS, Xen, Wireshark dissector, and iSCSI-direct (`libiscsi`,
which pulls in `rdma-core`/`pandoc`).

`patches/0001-no-ceph-gluster-xen-wireshark-libiscsi.patch` removes `amd64` from
`ARCHES_CEPH`, `ARCHES_GLUSTER`, `ARCHES_XEN`, and `ARCHES_WIRESHARK` in
`debian/arches.mk`, disables `storage_iscsi_direct`/`libiscsi` in `debian/rules`,
drops the six build dependencies and `libvirt-daemon-driver-storage-iscsi-direct`
from `debian/control.in`, and regenerates `debian/control` so `process-templates.py`
stays in sync. `indep-root` is `stage4` so the seven `Architecture: all` packages
match `+1yohane1`.

## Partly restored (2026-12-25): Wireshark dissector and libiscsi back

With `wireshark` and `libiscsi` (`rdma-core`) built, `libvirt-wireshark` and `libvirt-daemon-driver-storage-iscsi-direct` are restored at `revision` 2 (`11.3.0-3+deb13u3+1yohane2`); only Ceph, GlusterFS, and Xen remain trimmed.
