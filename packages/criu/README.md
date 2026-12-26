Source: criu
Applies-To: 4.1.1-1
Kind: libniji-workaround
Status: active (temporary workarounds for libniji#49, #50, and #51)

# criu

Temporary quilt workarounds for three clean-room `libniji` header bugs:
- `duskglow/libniji#49`: `<signal.h>` defines `FP_XSTATE_MAGIC1/2` in decimal, colliding with hex redefinitions under `-Werror`.
- `duskglow/libniji#50`: `<sys/ptrace.h>` omits `struct __ptrace_rseq_configuration` and `PTRACE_PEEKSIGINFO_SHARED`.
- `duskglow/libniji#51`: `<sys/msg.h>` omits `struct msgbuf` under `_GNU_SOURCE`.

Remove once fixed in a `libniji` snapshot.
