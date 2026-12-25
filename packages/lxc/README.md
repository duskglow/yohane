Source: lxc
Applies-To: 1:6.0.4-4+deb13u4
Kind: libniji-workaround
Status: active

# lxc

## Do not suppress `<linux/mount.h>` in config.h (2026-12-24)

`meson.build` defines `_LINUX_MOUNT_H` in `config.h` as a legacy workaround for header
conflicts between `<sys/mount.h>` and `<linux/mount.h>`. Because `libniji`'s `<sys/mount.h>`
currently obtains `struct mount_attr` via `#include <linux/mount.h>` (while meson's probe runs
without `config.h`), compiling LXC fails with `field 'attr' has incomplete type`.

`patches/0001-libniji-no-suppress-linux-mount-h.patch` removes `srcconf.set('_LINUX_MOUNT_H', true)`
so `<sys/mount.h>` includes `<linux/mount.h>` cleanly. Restore once `libniji` defines
`struct mount_attr` directly in `<sys/mount.h>`.

## Restored (2026-12-25): unpatched on libniji 2026-12-24.2

`duskglow/libniji#47` is fixed in `snapshot-2026-12-24.2`. Temporary patch removed; `keep-plus1` and `revision` 2 keep the version above `+1yohane1` (decision 43).
