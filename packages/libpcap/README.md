Source: libpcap
Applies-To: 1.10.5-2 (excalibur)
Kind: dependency trim (decision 24)
Status: restored 2026-12-22 (full build with Bluetooth capture)

# libpcap

## No Bluetooth capture (2026-12-06)

**Permanent for the server set (decision 24).** Yohane builds libpcap without its Bluetooth capture module, so
`libpcap0.8t64` doesn't depend on `libbluetooth3`.

**Why:** tcpdump (batch 1 of the new packages) needs libpcap, and libpcap's build dependency on `libbluetooth-dev`
brought in bluez, whose own build dependencies reach the desktop stack: 527 of the 536 new sources batch 1 would
otherwise need (`tools/builddeps` chain report, `batch1.why`). Capturing packets from Bluetooth adapters isn't
something a server distribution needs; capture on network interfaces, USB and D-Bus is unchanged.

**How:** `drop-build-deps` lists `libbluetooth-dev`; `tools/buildone` removes it from `debian/control` with
`tools/trimcontrol`. libpcap's configure detects Bluetooth support on its own (debian/rules doesn't ask for it), so
without the headers it simply builds without that module. No patch is needed.

**Restore** if Yohane ships a desktop or anything that needs Bluetooth capture: remove the line from
`drop-build-deps`, and bluez joins the build closure.

## Restored (2026-12-22)

Removed `drop-build-deps` now that BlueZ is in the archive; kept in `+1` series at `revision` 2 (`keep-plus1`, decision 43).
