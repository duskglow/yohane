# gtkwave

## System `<regex.h>` on Linux (`0001-use-system-regex-h.patch`)

**Problem.** `src/globals.h` unconditionally includes its bundled `gnu_regex.h`
(which sets `#define _REGEX_H 1`), and `src/regex.c` then includes `<regex.h>`
on `__linux__`. On libniji `2.39+niji20261228.1-1`, `<regex.h>` ignores a
pre-defined `_REGEX_H` and redeclares `struct re_pattern_buffer` and the POSIX
regex API (https://github.com/duskglow/libniji/issues/58).

**Change.** Include `<regex.h>` instead of `gnu_regex.h` on `__linux__`,
matching what `src/regex.c` already links against on Linux. Remove this patch
once https://github.com/duskglow/libniji/issues/58 lands in a libniji snapshot.
