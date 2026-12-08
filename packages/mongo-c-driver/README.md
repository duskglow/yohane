Source: mongo-c-driver
Applies-To: 1.30.4-1+deb13u5 (excalibur)
Kind: bootstrap (build order)
Status: active

# mongo-c-driver

Added in batch 2 of the new packages (2026-12-06), for postfix's MongoDB lookup tables (`libmongoc-dev`).

## Bootstrap with libmongocrypt (2026-12-07)

**Temporary.** mongo-c-driver and libmongocrypt build-depend on each other: mongo-c-driver needs
`libmongocrypt-dev`, and libmongocrypt needs `libbson-dev`, which mongo-c-driver builds. Debian breaks the cycle
with its own profile `pkg.mongo-c-driver.no-libmongocrypt`, which builds only libbson.

**How:** three builds, in order:

1. mongo-c-driver with `build-profiles` = `pkg.mongo-c-driver.no-libmongocrypt` (libbson only);
2. libmongocrypt, against that libbson;
3. mongo-c-driver again in full: `build-profiles` removed and `rebuild` set to 2, so its binaries (libbson
   included) are versioned `+0yohane2`.

**Done when** step 3 is published; this section then records it and `Status:` becomes `done`.
