Source: libcaca
Applies-To: 0.99.beta20-5+deb13u1
Kind: dependency trim
Status: active

# libcaca

## Without imlib2 (2026-12-17)

`--enable-imlib2` lets `img2txt` and `cacaview` load more image formats through imlib2, whose libheif plugin pulls in
ffmpeg and with it a dependency cycle through the media batch. `patches/0001-no-imlib2.patch` configures
`--disable-imlib2` (the tools still read the formats libcaca loads itself), and `drop-build-deps` removes
`libimlib2-dev`. The library (for ffmpeg's and GStreamer's caca outputs) is unchanged. The version is
`0.99.beta20-5+deb13u1+1yohane1` (decision 41).

**Restore** once imlib2 is built (after the media batch): remove the patch and `drop-build-deps`.

**Second patch (same day).** Without imlib2, `cacaview` and `img2txt` use libcaca's own image loader
(`src/common-image.c`), which calls `_caca_alloc2d`: internal to the library (hidden symbols) and undeclared there,
so GCC 14 stops. `patches/0002-no-imlib2-alloc2d.patch` does the same overflow-checked allocation inline.
Upstream would hit this too on any build without imlib2; worth keeping until upstream fixes it.
