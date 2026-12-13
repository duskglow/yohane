Source: mpg123
Applies-To: 1.32.10-1+deb13u1
Kind: dependency trim (decision 24)
Status: drop-build-deps active (NAS, JACK, OpenAL, PortAudio outputs out)

# mpg123

Four of mpg123's audio output modules are left out because Yohane doesn't build their libraries yet: NAS
(`libaudio-dev`), JACK (`libjack-dev`), OpenAL (`libopenal-dev`) and PortAudio (`portaudio19-dev`). The ALSA, PulseAudio
and OSS outputs stay. Upstream's configure picks the modules it finds, and `debian/mpg123.install` takes whatever was
built, so no patch is needed. The `mpg123-nas`, `mpg123-jack`, `mpg123-openal` and `mpg123-portaudio` wrapper
scripts are still installed, but they fail with "unknown output module" until the modules come back.
`drop-build-deps` changes the source, so the version is `+1yohane1`.
