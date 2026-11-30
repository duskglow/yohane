Source: jemalloc
Applies-To: 5.3.0-3
Kind: build-fix
Status: active

# jemalloc

## 0001: include `<math.h>` before the `extern "C"` block (2026-11-30)

**Problem.** libniji's `<math.h>` (snapshot 2026-11-29.2) declares `issignaling` and `iscanonical` in C++ as one
overload per floating type. It closes its own `extern "C"` around them, but when the first include of `<math.h>`
sits inside the includer's own `extern "C"` block, the overloads still get C linkage and g++ rejects them
("conflicting declaration of C function"). `src/jemalloc_cpp.cpp` includes `jemalloc_preamble.h`, which includes
`<math.h>`, inside such a block, so stage 3 failed.

**Change.** `0001-math-h-before-extern-c.patch` includes `<math.h>` before the block, so the include inside it is a
no-op. A Yohane-side fix, because a libniji fix would need a new snapshot in the middle of stages 3 and 4.

**Temporary.** Reported to libniji (header gap, 2026-11-30). Drop this once the fix is imported.
