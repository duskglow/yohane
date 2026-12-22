Source: mpg123
Applies-To: 1.32.10-1+deb13u1
Kind: dependency trim (decision 24)
Status: restored 2026-12-22 (full build with JACK, OpenAL, PortAudio, NAS outputs)

# mpg123

Four of mpg123's audio output modules are left out because Yohane doesn't build their libraries yet: NAS
(`libaudio-dev`), JACK (`libjack-dev`), OpenAL (`libopenal-dev`) and PortAudio (`portaudio19-dev`). The ALSA, PulseAudio
and OSS outputs stay. Upstream's configure picks the modules it finds, and `debian/mpg123.install` takes whatever was
built, so no patch is needed. The `mpg123-nas`, `mpg123-jack`, `mpg123-openal` and `mpg123-portaudio` wrapper
scripts are still installed, but they fail with "unknown output module" until the modules come back.
`drop-build-deps` changes the source, so the version is `+1yohane1`.

## Restored (2026-12-22)

Removed `drop-build-deps` now that all optional audio libraries are in the archive; kept in `+1` series at `revision` 2 (`keep-plus1`, decision 43).
