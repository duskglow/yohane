Source: alsa-plugins
Applies-To: 1.2.12-2
Kind: dependency trim (decision 24)
Status: restored 2026-12-22 (full build with JACK, FFmpeg, libsamplerate plugins)

# alsa-plugins

`libasound2-plugins` is a dependency of `pulseaudio`; its PulseAudio plugin is what sends ALSA programs' sound to
PulseAudio on the desktop. Yohane builds it without the plugins whose libraries it doesn't build yet:

- JACK (`jack` plugin): `--disable-jack`.
- FFmpeg (`a52` AC-3 encoder and `lavrate` resampler): `--disable-libav`.
- libsamplerate (`samplerate` resampler; libsamplerate needs FFTW): `--disable-samplerate`.

`0001-rules-no-jack-libav-samplerate.patch` sets those options; `drop-build-deps` drops their build dependencies.
Version `+1yohane1`. Restore once JACK, FFmpeg and FFTW are built.

## Restored (2026-12-22)

Removed `drop-build-deps` and `0001-rules-no-jack-libav-samplerate.patch` now that JACK, FFmpeg, and libsamplerate are in the archive; uses `patches/0001-libjack-jackd2-dev.patch` because Yohane ships `jackd2` (`libjack-jackd2-dev`, unversioned `Provides: libjack-dev`); `revision` 2.
