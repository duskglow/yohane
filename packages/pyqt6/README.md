Source: pyqt6
Applies-To: excalibur
Kind: dependency trim + nodoc fix
Status: active

# pyqt6

- `0001-drop-qtpdf.patch`: drops `qt6-pdf-dev` and the optional
  `python3-pyqt6.qtpdf` binary package (matching Debian's non-webengine
  architectures) so PyQt6 builds without `qt6-webengine` (Chromium).
- `0002-nodoc-examples-indep.patch`: guards `execute_after_dh_installexamples-indep`
  under `DEB_BUILD_OPTIONS=nodoc` (where `dh_installexamples` skips installing
  example scripts) and enables parallel `-j8` in `PYBUILD_BUILD_ARGS`.
- `indep-root: stage4` keeps `pyqt6-dev`, `pyqt6-dev-tools`, and `pyqt6-examples`
  version-aligned.
