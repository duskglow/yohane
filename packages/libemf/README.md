# libemf

## Top-level `<byteswap.h>` include (`0001-top-level-byteswap-include.patch`)

`libemf/libemf.cpp` includes `<byteswap.h>` inside the body of `EMF::swab(DWORD)`, which fails to compile under C++ when `<byteswap.h>` contains linkage specifications or inline function definitions. Move `#include <byteswap.h>` to file scope.
