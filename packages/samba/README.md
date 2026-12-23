Source: samba
Applies-To: 2:4.22.11+dfsg-0+deb13u3
Kind: dependency trim (decision 24)
Status: active

# samba

## Without Ceph, GlusterFS, and MinGW winexe (2026-12-23)

Yohane does not build Ceph (`libcephfs-dev`, `librados-dev`), GlusterFS (`libglusterfs-dev`), or the Windows MinGW
cross-compilers (`gcc-mingw-w64-i686-win32`, `gcc-mingw-w64-x86-64-win32`, used only for `winexe`).

`drop-build-deps` removes those five build dependencies. `patches/0001-no-ceph-gluster-winexe.patch` omits
`samba-vfs-ceph` and `samba-vfs-glusterfs` via `omit-pkgs` (which also passes `--disable-cephfs` and skips
`ctdb_mutex_ceph_rados_helper`), removes `ctdb_mutex_ceph_rados_helper.7` from `debian/ctdb.install`, and removes
`winexe` / `winexe.1` from `debian/samba-common-bin.install`. All core Samba, SMB client/server, AD DC, `winbind`,
CTDB, `talloc`, `tevent`, `tdb`, `ldb`, and Python bindings build unchanged. `indep-root` is set to `stage4` for
`samba-common` and `samba-ad-provision`.

**Restore** once Ceph, GlusterFS, and MinGW are built: remove `drop-build-deps` and the patch, and keep the source
in the `+1` series with `keep-plus1` and `revision` 2 (decision 43).
