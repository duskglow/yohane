# snapper

## Dropped build dependency (`locales-all`)

`snapper` build-depends on `locales-all` for its locale test suite. `locales-all`
comes from glibc and is not provided by libniji. Dropping `locales-all` via
`drop-build-deps` allows `snapper` to build cleanly.

## Temporary `_ISOC11_SOURCE` for C++11 `<cstdlib>` (`0001-isoc11-for-cstdlib.patch`)

**Problem.** `snapper/AppUtil2.cc` sets `#define _POSIX_C_SOURCE 200809L` and
`#undef _GNU_SOURCE` under `-std=c++11`. On libniji `2.39+niji20261228.1-1`,
`<stdlib.h>` hides `at_quick_exit` and `quick_exit` unless `__USE_ISOC11` is
defined, causing libstdc++ `<cstdlib>` to fail (https://github.com/duskglow/libniji/issues/59).

**Change.** Define `_ISOC11_SOURCE 1` alongside `_POSIX_C_SOURCE 200809L` in
`snapper/AppUtil2.cc`, preserving XSI `strerror_r` while exposing C11/C++11
`quick_exit` declarations. Remove this patch once https://github.com/duskglow/libniji/issues/59 lands in a libniji
snapshot.
