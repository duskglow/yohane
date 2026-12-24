Source: gvfs
Applies-To: 1.57.2-2+deb13u1
Kind: dependency trim (decision 24)
Status: partly restored 2026-12-23 (SMB, Blu-ray, and Bluetooth backends restored; NFS/GOA/AFC still trimmed)

# gvfs

gvfs gives Thunar the trash, mounting of USB sticks and other disks (through udisks2), phones and
cameras, audio CDs, and network locations. Yohane builds it without the backends whose libraries it doesn't
build yet: SMB/Windows shares (samba), NFS (libnfs), GNOME Online Accounts with Google and OneDrive
(gnome-online-accounts, libgdata, msgraph), Apple devices (libimobiledevice, libplist) and Blu-ray metadata
(libbluray). 0001 turns them off in `debian/rules` and drops their files from `gvfs-backends.install`;
`drop-build-deps` drops their libraries (and libbluetooth, which gvfs no longer uses). Restore each with its
library; SMB first, since it's the one desktop users miss.

## Restored (2026-12-23)

Restored `libsmbclient-dev`, `libbluray-dev`, and `libbluetooth-dev` backends (`gvfsd-smb`, `gvfsd-smb-browse`) now that Samba is in the archive; bumped `revision` to 2.
