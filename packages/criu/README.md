Source: criu
Applies-To: 4.1.1-1
Kind: libniji-workaround
Status: active (temporary workarounds for libniji#49 and libniji#50)

# criu

Temporary quilt workarounds for two clean-room `libniji` header bugs:
- `duskglow/libniji#49`: `<signal.h>` defines `FP_XSTATE_MAGIC1/2` in decimal, colliding with hex redefinitions under `-Werror`.
- `duskglow/libniji#50`: `<sys/ptrace.h>` defines `PTRACE_GET_RSEQ_CONFIGURATION` without `struct __ptrace_rseq_configuration`.

Remove once `#49` and `#50` are fixed in a `libniji` snapshot.
