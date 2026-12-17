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
