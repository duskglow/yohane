Source: upower
Applies-To: 1.90.9-1
Kind: dependency trim (decision 24)
Status: 0001 + drop-build-deps active (batch 7, decision 45)

# upower

UPower reports batteries and power supplies (xfce4-power-manager uses it). Yohane builds it without
libimobiledevice (battery levels of connected iPhones and iPads): `-Didevice=disabled` (0001),
`libimobiledevice-dev` in `drop-build-deps`. Restore with libimobiledevice.
