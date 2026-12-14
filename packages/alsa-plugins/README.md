Source: alsa-plugins
Applies-To: 1.2.12-2
Kind: dependency trim (decision 24)
Status: 0001 + drop-build-deps active (JACK, FFmpeg and libsamplerate plugins out)

# alsa-plugins

`libasound2-plugins` is a dependency of `pulseaudio`; its PulseAudio plugin is what sends ALSA programs' sound to
PulseAudio on the desktop. Yohane builds it without the plugins whose libraries it doesn't build yet:

- JACK (`jack` plugin): `--disable-jack`.
- FFmpeg (`a52` AC-3 encoder and `lavrate` resampler): `--disable-libav`.
- libsamplerate (`samplerate` resampler; libsamplerate needs FFTW): `--disable-samplerate`.

`0001-rules-no-jack-libav-samplerate.patch` sets those options; `drop-build-deps` drops their build dependencies.
Version `+1yohane1`. Restore once JACK, FFmpeg and FFTW are built.
