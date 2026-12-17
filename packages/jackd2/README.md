Source: jackd2
Applies-To: 1.9.22~dfsg-4
Kind: dependency trim
Status: active

# jackd2

## Without the FireWire backend (2026-12-17)

On amd64 Debian builds JACK's FireWire audio backend (`jackd2-firewire`, `--firewire`) against FFADO, which pulls in
a large chain Yohane doesn't build (decision 24: heavy optional features off; the media batch cut list). So
`drop-build-deps` removes `libffado-dev`, and `patches/0001-no-firewire.patch` drops `--firewire` from debian/rules
and the `jackd2-firewire` package from debian/control. JACK itself, ALSA and D-Bus support are unchanged. The version
is `1.9.22~dfsg-4+1yohane1` (decision 41).

**Restore** if FFADO is ever built: remove the patch and `drop-build-deps`.
