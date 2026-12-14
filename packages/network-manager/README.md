Source: network-manager
Applies-To: 1.52.1-1devuan1
Kind: dependency trim (decision 24)
Status: 0001 + drop-build-deps active (batch 7, decision 45)

# network-manager

NetworkManager manages the desktop's network connections. Yohane builds it without Bluetooth dial-up
networking (DUN), because BlueZ isn't built yet: `-Dbluez5_dun=false` (0001), `libbluetooth-dev` in
`drop-build-deps`. Restore with BlueZ.
