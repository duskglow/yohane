Source: zxing-cpp
Applies-To: excalibur
Kind: build-profile
Status: active

# zxing-cpp

## Without the test suite (2026-12-17)

Its tests need python3-opencv (OpenCV, which the media batch cuts). Yohane builds it with `nocheck`
(`build-profiles`). The library is unchanged. Media batch (GStreamer's zxing barcode plugin).

**Restore** once OpenCV is built: remove `build-profiles`.
