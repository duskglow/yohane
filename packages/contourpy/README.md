# contourpy

## Test cycle break (`build-profiles`)

`contourpy` and `matplotlib` have a mutual test-only build dependency
(`python3-matplotlib <!nocheck>` / `python3-contourpy <!nocheck>`). Building
`contourpy` with the standard Debian `nocheck` profile breaks the cycle cleanly
with zero source patches.
