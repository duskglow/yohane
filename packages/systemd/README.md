Source: systemd
Applies-To: excalibur
Kind: bootstrap-profile
Status: restored 2026-12-13 (was: active)

# systemd

**Bootstrap only (decision 16).** During the bootstrap, Yohane builds systemd without BPF, cryptsetup, fido2, qrencode, xen and other optional integrations (pulls LLVM/clang, the kernel tools, xen).
This keeps large build-dependency chains out of the minimal bootstrap set (they were found with
`tools/builddeps`' chain report, `T2.why`).

**How:** built with the Debian build profile(s) `stage1` the package already defines.

**Restored in the full pass,** once the system rebuilds itself; Snow Halation ships the full-featured build.

## Stage 2: dropped build dependencies (rsync)

Listed as "rsync | meson (>= 1.3.0~)". sbuild installs only the first alternative, and rsync is not in Yohane's build set; meson is. Dropping rsync leaves meson.

Found by stage 2, whose build root holds only Yohane's archive (design section 4): stage 1 could still install these from Devuan.

## Restored (2026-12-13)

The build dependencies dropped in the bootstrap (`rsync`) are in Yohane's archive now, so `drop-build-deps` is removed and the package builds as in Debian again. That brings back the build as in Debian (rsync is only used by the build); the packages are the same.

**Version.** `257.13-1~deb13u1+0yohane1`, which sorts above the `257.13-1~deb13u1yohane1` it shipped as (checked with `dpkg --compare-versions`).

**Version, corrected (2026-12-13).** The restore above first built `257.13-1~deb13u1+0yohane1`. Its `Architecture: all` packages, built in the indep stage, carry the source version unchanged, so they came out as plain `257.13-1~deb13u1`, which sorts below the `257.13-1~deb13u1yohane1` builds that shipped, and the archive kept the old ones. `keep-plus1` (decision 43) keeps the source in the `+1` series instead: `257.13-1~deb13u1+1yohane1` for every package built from it, checked with `dpkg --compare-versions` against the shipped builds and Debian's next revision.

## Security policy: Yohane sets the syscall filter groups (owner, 2026-12-15)

The owner's rule, for systemd and for every other package: a package lives on Yohane's system, so it does not decide
Yohane's security posture. When a package's policy (systemd's `SystemCallFilter=` groups, a program's own seccomp
allow-list, a hardening default) conflicts with Yohane's, Yohane changes the package. This is never a reason to
weaken Yohane.

The one exception is the **kernel**. Its ABI is famously stable, and Yohane does not interfere with it
without a very good reason. The bar is very high, but it is not closed: a good enough reason can still
justify it.

**mseal.** libniji seals its trusted locale and loader mappings with `mseal` (TRUST-MSEAL). Under a seccomp filter
that does not allow the call, it would be killed, so libniji skips sealing in any filtered process. Yohane's policy
is that services under systemd's filter groups seal on any kernel that supports `mseal`, so the groups services use
must allow it.

- **systemd 257.13 (this release):** already allowed. Upstream lists `mseal` in `@default` (since v257, checked in
  `src/shared/seccomp-util.c` of 257.13), and `@system-service` includes `@default`. libseccomp 2.6.0 resolves the
  name. No patch needed.
- **On every new systemd version:** check `mseal` is still in `@default`, either with
  `systemd-analyze syscall-filter @default | grep -w mseal` or in `seccomp-util.c`. If it has gone, patch it back in.
- **A systemd-init variant of Yohane (a future Debian- or Ubuntu-based one):** this is where the policy really
  applies, since services there run under `SystemCallFilter=`. An older systemd (Ubuntu 24.04's 255 lacks `mseal`
  even in `@known`; a Debian 13 or Ubuntu 25.04+ base already carries 257 or later) gets a patch adding it to `@default`, along with a libseccomp that knows the call. Allowing it
  costs nothing on kernels without `mseal`: the call just returns `ENOSYS`.

Yohane itself boots sysvinit, so on the stock system no service runs under these groups today. The filters a
Yohane system does meet come from programs that sandbox themselves, such as OpenSSH's pre-auth child or browser
content processes. The same rule applies to those if their allow-lists ever stand in the way of Yohane's policy.
