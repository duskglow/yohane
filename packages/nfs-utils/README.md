Source: nfs-utils
Applies-To: 1:2.8.3-1 (excalibur)
Kind: build fix
Status: active

# nfs-utils

Added in batch 1 of the new packages (2026-12-06): `nfs-common` and `nfs-kernel-server`.

## 0001: exportfs checks lockf's result (0001-exportfs-check-lockf-result.patch)

**Problem.** nfs-utils compiles with `-Werror=unused-result`, and `exportfs` calls `lockf()` twice without looking
at the result. The C library declares `lockf()` warn-unused-result when fortification is on (Debian builds with
`-D_FORTIFY_SOURCE=2`), so the build stops: "ignoring return value of 'lockf' declared with attribute
'warn_unused_result'". This is not a libniji difference: stock glibc 2.39 rejects the same code with the same flags
(checked 2026-12-06). Debian builds trixie against glibc 2.41, which apparently doesn't hit it; Yohane's C library
follows 2.39.

**Fix.** `exportfs` now checks both calls and logs a warning (`xlog`, as the rest of the file does) when locking
or unlocking its lock file fails. When locking works, nothing changes.

**Restore** never needed; harmless if the C library stops warning.
