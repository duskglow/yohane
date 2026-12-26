Source: criu
Applies-To: 4.1.1-1
Kind: libniji-workaround
Status: active (temporary workaround for https://github.com/duskglow/libniji/issues/49)

# criu

`compel/arch/x86/include/uapi/compel/asm/fpu.h` defines `FP_XSTATE_MAGIC1` and `FP_XSTATE_MAGIC2`
as hex literals under `-Werror`, colliding with decimal definitions exposed by libniji's `<signal.h>`
(filed as `duskglow/libniji#49`). `0001-libniji-fp-xstate-magic-redef.patch` adds `#undef` guards
before the redefinitions. Remove once `#49` is fixed in a libniji snapshot.
