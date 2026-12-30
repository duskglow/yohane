# opencv

## Add `python3-numpy` to `Build-Depends` (`0001-bdep-python3-numpy.patch`)

`modules/python/CMakeLists.txt` runs `import numpy; print(numpy.get_include())` during configure, while `dh-sequence-numpy3` only installs `python3-numpy-dev` (not `python3-numpy`). Explicitly list `python3-numpy` in `Build-Depends`.
