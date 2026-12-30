# libfabric

## Temporary `<sys/uio.h>` include (`0001-sys-uio-for-iovec.patch`)

`prov/lpp/include/linux/klpp/klpp_shared.h` includes `<bits/types/struct_iovec.h>` directly, which is missing on `libniji 2.39+niji20261229.2-1` (https://github.com/duskglow/libniji/issues/65). Include `<sys/uio.h>` instead until `#65` lands.
