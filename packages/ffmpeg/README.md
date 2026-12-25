Source: ffmpeg
Applies-To: 7:7.1.6-0+deb13u1
Kind: dependency trim
Status: active

# ffmpeg

## Without SMB, OCR, speech recognition and codec2 (2026-12-17)

Media batch trims (decision 24: heavy optional features off). Four of ffmpeg's optional libraries pull in large
chains Yohane doesn't build yet:

- **libsmbclient** (the `smb://` protocol, in the -extra flavour): Samba, and through it Ceph and the MinGW
  cross-compilers;
- **Tesseract** (the `ocr` filter, -extra flavour);
- **PocketSphinx** (the `asr` speech-recognition filter);
- **codec2** (the amateur-radio speech codec; its build needs GNU Octave).

`patches/0001-no-smb-ocr-asr-codec2.patch` removes `--enable-libcodec2`, `--enable-libtesseract` and
`--enable-libsmbclient` from debian/rules and configures `--disable-pocketsphinx`. `drop-build-deps` removes their
build dependencies. Every codec and format otherwise builds as in Debian, including the -extra flavour
(`libavcodec-extra` and friends). The version is `7:7.1.6-0+deb13u1+1yohane1` (decision 41); its Architecture: all
packages are Yohane's builds too (indep stage).

**Restore** each as its library gets built: remove it from the patch and `drop-build-deps`.

## Bootstrap: stage 1 first (2026-12-17, temporary)

chromaprint, ffms2, x264 and libplacebo build-depend on ffmpeg, and ffmpeg on them. Debian's own answer is the
`pkg.ffmpeg.stage1` profile, which builds ffmpeg without those (and the other libraries marked `<!pkg.ffmpeg.stage1>`).
So ffmpeg builds once with it (`build-profiles`), then they build, then `pkg.ffmpeg.stage1` is removed and ffmpeg
rebuilds in full with `revision` 2, so the full build sorts above the stage 1 one.

**Flite and frei0r too (same day):** the `flite` speech-synthesis source and the frei0r effect plugins need TeX
Live and OpenCV to build. The patch now also drops `--enable-libflite` and configures `--disable-frei0r`, and
`drop-build-deps` removes `flite1-dev`, `frei0r-plugins-dev` and `frei0r-plugins`.

**Stage 1 done (same day):** chromaprint, ffms2, x264 and libplacebo built against the stage 1 ffmpeg, so
`build-profiles` is gone and `revision` is 2: `7:7.1.6-0+deb13u1+1yohane2` is the full build, for the stage4 and
indep builds alike. (The stage 1 indep build also predates the flite/frei0r change; one source, one version.)

## Partly restored (2026-12-24): libsmbclient and libflite back

With Samba (`libsmbclient-dev`) and flite (`flite1-dev`) built, `--enable-libsmbclient` and
`--enable-libflite` are restored at `revision` 3 (`7:7.1.6-0+deb13u1+1yohane3`).

## Partly restored (2026-12-24): codec2, PocketSphinx, and Tesseract back

Only `frei0r` remains trimmed at `revision` 4 (`7:7.1.6-0+deb13u1+1yohane4`).
