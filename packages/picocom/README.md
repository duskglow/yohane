# picocom

## Temporary `__MAX_BAUD` fallback (`0001-max-baud-fallback.patch`)

**Problem.** `termios2.c` checks `speed > __MAX_BAUD`, which is not yet defined
by `libniji 2.39+niji20261229.1-1` `<termios.h>` (https://github.com/duskglow/libniji/issues/62).

**Change.** Fallback `#define __MAX_BAUD B4000000` when undefined. Remove once
https://github.com/duskglow/libniji/issues/62 lands in a libniji snapshot.
