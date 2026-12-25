Source: pulseaudio
Applies-To: 17.0+dfsg1-2
Kind: dependency trim (decision 24)
Status: 0001 + 0002 + drop-build-deps active (Bluetooth, JACK, LIRC, equalizer, virtual surround out; simple database)

# pulseaudio

PulseAudio is built without the parts whose libraries Yohane doesn't build yet, so the desktop gets sound now
rather than after BlueZ, JACK, LIRC, FFTW (with MPI) and Samba:

- Bluetooth audio (`pulseaudio-module-bluetooth`; BlueZ and SBC): `-Dbluez5=disabled -Dbluez5-gstreamer=disabled`.
- JACK (`pulseaudio-module-jack`): `-Djack=disabled`.
- LIRC infrared remotes (`pulseaudio-module-lirc`): `-Dlirc=disabled`.
- The equalizer (`pulseaudio-equalizer`; FFTW): `-Dfftw=disabled`.
  The virtual surround sink (`module-virtual-surround-sink`) needs FFTW too, so
  `0002-install-no-virtual-surround.patch` leaves it out of the `pulseaudio` package.
- The settings database uses PulseAudio's own simple file format (`-Ddatabase=simple`) instead of TDB, which
  comes from Samba. On a fresh system this makes no difference you can see: PulseAudio remembers volumes and
  devices either way.

`0001-rules-yohane-trims.patch` sets those options and leaves the four packages out with `dh -N`;
`drop-build-deps` drops their build dependencies. Version `+1yohane1`.

## Partly restored (2026-12-24): Bluetooth, SBC, FFTW3, JACK2, and TDB back

Only `liblirc-dev` (`pulseaudio-module-lirc`) remains trimmed at `revision` 2.
