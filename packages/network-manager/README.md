Source: network-manager
Applies-To: 1.52.1-1devuan1
Kind: dependency trim (decision 24)
Status: restored 2026-12-22 (full build with BlueZ DUN)

# network-manager

NetworkManager manages the desktop's network connections. Yohane builds it without Bluetooth dial-up
networking (DUN), because BlueZ isn't built yet: `-Dbluez5_dun=false` (0001), `libbluetooth-dev` in
`drop-build-deps`. Restore with BlueZ.

## Restored (2026-12-22)

Removed `drop-build-deps` and `0001-rules-no-bluez-dun.patch` now that BlueZ is in the archive; kept in `+1` series at `revision` 2 (`keep-plus1`, decision 43).
