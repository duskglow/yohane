Source: pyqt6
Applies-To: excalibur
Kind: dependency trim
Status: active (drops qt6-pdf-dev / python3-pyqt6.qtpdf until qt6-webengine is built)

# pyqt6

Drops `qt6-pdf-dev` and the optional `python3-pyqt6.qtpdf` binary package
(matching Debian's non-webengine architectures) so the full PyQt6 stack can
build without pulling in `qt6-webengine` (Chromium). `indep-root: stage4`
keeps `pyqt6-dev` and `pyqt6-examples` version-aligned.
