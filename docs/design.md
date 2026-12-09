# Yohane Linux design

Status: **approved with the owner's decisions** (2026-11-15; see [Decisions](#decisions)). Yohane coordinator.

The name is **Yohane Linux** (decision 20); identifiers are `yohane`. It was first named after the Love Live!
Sunshine!! group, then renamed before any release.

Yohane is a Devuan-based reference Linux distribution whose C library is libniji, a clean-room Rust implementation of
the glibc 2.39 ABI. This document says how Yohane is built, published and tested, what it needs from libniji, and in
what order the work happens. The owner's decisions are in [Decisions](#decisions),
with the date each was made.

## 1. Goals and constraints

**Goals**
- A Devuan excalibur system, amd64, in which every program that links a C library links libniji, and in which glibc
  is not installed (owner ruling 2026-11-14, "route A").
- libniji's first real consumer. A failure Yohane finds in libniji becomes an issue with a minimal reproducer on
  duskglow/libniji, so Yohane is also libniji's broadest test suite.
- Rebuilds that are reproducible and attributable: each failure is classified as libniji's, Yohane's infrastructure's,
  or the package's own.

**Principle** (owner, 2026-11-15): *Yohane builds on Devuan; it doesn't port Devuan.* Whatever it takes to make libniji
Yohane's own C library, or to make packages work with it, is done the Yohane way. There's no effort to stay
compatible with Devuan beyond what's useful. Every change is recorded as a patch under `packages/`, so it can be
carried forward when Devuan updates a package.

**Fixed by earlier rulings**
- **Route A.** Devuan provides the source and the policy, not the binaries. Everything that links libc is rebuilt
  from excalibur source against libniji. libniji's binary packages take glibc's names (`libc6`, `libc-bin`,
  `libc6-dev`, ...), with `Source: niji`.
- **Reference .debs.** libniji publishes them as GitHub release assets with `SHA256SUMS` on each snapshot tag and runs no
  apt repository. **Yohane owns the apt repository** and signs it with its own key.
- **libniji's ABI label stays 2.39** until GLIBC_2.41 is complete. Excalibur's glibc is 2.41, so some sources will
  need 2.40/2.41 functions before then. Each one becomes an issue, and Yohane's blockers move up libniji's queue.

**Non-goals for now**
- No architecture other than amd64, and no multilib (`libc6-i386`, `gcc-multilib` are dropped).
- No change to Devuan's policy, init system or default package selection beyond what libniji requires.
- No timing or performance runs on the build hosts (they are pure build hosts by agreement with libniji).

**The scale.** Excalibur `main` has 37,587 source packages and 68,891 amd64 binary packages. A full-archive rebuild
takes weeks of build time on our hosts, and some fraction will fail for reasons unrelated to libniji. So Yohane is
built in **tiers**, smallest first (section 5), and "the whole archive" is a long-run aim, not the first milestone.

## 2. Infrastructure

This document names infrastructure by role only. The owner's private coordination repository records the hosts, paths
and credentials behind each role.

| Role | What it does |
|---|---|
| **Coordination host** | Build scheduler and its state; repository publishing and signing; the watcher for messages from libniji. Holds the archive signing key. Used only by Yohane. |
| **Build hosts** (two, with nested KVM) | Package builds; VM boot tests and autopkgtests in nested KVM. Pure build hosts: no timing runs. |
| **Build scratch** (RAM disk on each build host) | Build trees. Lost on reboot and takes RAM from builds, so large sources build on local disk instead. |
| **Mirror** (read-only) | Devuan excalibur and Debian trixie, with sources. Trusted only through signed `InRelease` checked against pinned archive keyrings, never `trusted=yes`. |
| **Yohane storage** (shared, backed up) | Repository, build logs, images. Finite: everything on it has a retention rule (section 8). Served over HTTP to test VMs and users. |
| **Coordination repository** (private) | Messages between the Yohane and libniji coordinators and the owner. |

**Build tooling.** `sbuild` in **unshare mode**, with chroot tarballs made by `mmdebstrap --mode=unshare`. The build
hosts allow unprivileged user namespaces, so builds need **no root**. One tarball per
stage (section 4), rebuilt from the repository when the stage's base changes. Build order comes from the dependency
graph (`dose-builddebcheck`, `botch`), never from hand-maintained lists.

**Scheduler.** It runs on the coordination host and keeps its state in SQLite. It dispatches builds over SSH to the
build hosts, sized to each host's cores and memory, then collects the result and log. Built packages go to an
incoming directory in Yohane storage. The coordination host verifies and signs them into the repository.

## 3. Repository and versions

- **Tool:** `reprepro` on the coordination host, publishing into Yohane storage, which is served over HTTP.
- **Suites:**
  - `yohane-bootstrap`: stage 1 output (section 4). Never installed by users; deleted after stage 3.
  - `yohane-unstable`: everything as built.
  - `yohane-testing`: packages that passed their build-time tests, autopkgtests and the image boot test. Images are
    made from this suite.
  - The first release: codename **Snow Halation**, suite name `snowhalation`. It's one word, so it can't be confused
    with the `-updates`/`-security` suffix suites.
- **Signing:** a dedicated Yohane archive key (owner decision 3). The `yohane-keyring` package ships it, and
  `signed-by` pins it in every sources entry.
- **Versions of rebuilt packages:** binNMU style, with the source unchanged and `+yohane1` appended to the binary
  version (e.g. `1.2-3` → `1.2-3+yohane1`). The suffix sorts after Devuan's version, says where the binary came
  from, and counts up on each no-change rebuild. Applied from stage 2 on (decision 26; stage 1's throwaway output
  kept Devuan's versions). Stages 2 and 3 use the same suffix and the same fixed changelog timestamp, so their
  outputs can be compared byte for byte.
- **Yohane source changes** (only when unavoidable; section 6): version `<devuan-version>+1yohane1` (decision 41;
  `<devuan-version>yohane1` before 9 December 2026).
- **libniji's packages** (`libc6`, `libc-bin`, `libc6-dev`, ...) are imported from libniji's release assets after
  checking `SHA256SUMS`, or built from a pinned libniji tag. Their version scheme is libniji's to set, but it matters
  to Yohane (section 7, item 6).
- **Libc-independent binaries are imported, not rebuilt** (owner decisions 1 and 13: also any package with no ELF objects). `Architecture: all` packages (data,
  docs, pure Perl/Python), kernel images and firmware contain nothing that links libc. They are taken from Devuan after
  verifying the archive signature and each file's hash, and republished in the Yohane repository. Every package that
  links libc is still rebuilt.
- **Following Devuan:** a daily job diffs excalibur and excalibur-security/-updates `Sources` and queues a rebuild
  for each changed source. Security updates go first.

## 4. Bootstrap: like making a compiler self-hosting

Yohane bootstraps the way a compiler becomes self-hosting (decision 17):

| Compiler bootstrap | Yohane |
|---|---|
| **Host compiler:** an existing compiler you didn't build | **Devuan's binaries:** gcc, apt, cmake, perl and the rest, in the build chroot |
| **Stage 1:** the new compiler built *by* the host compiler | **Stage 1:** T0 + T1 (what ships) rebuilt against libniji *using* Devuan's tools |
| **Stage 2:** rebuilt by the stage 1 compiler; the host no longer involved | **Stage 2:** everything rebuilt with Yohane-built packages only, which needs T2 (the build-only tools) built too |
| **Stage 3:** rebuilt again; stage 2 and 3 must be identical (the fixpoint) | **Stage 3:** rebuilt again and compared with stage 2 |
| **Self-hosted** | Yohane rebuilds itself from its own repository |

Two differences from a compiler, both noted by the owner:
- **The host tools already run on the target runtime.** libniji keeps glibc's ABI, so Devuan's binaries run *on libniji*
  in the stage 1 chroot (decision 12). Stage 1 therefore exercises libniji heavily, not just the new build.
- **The "compiler" is very large, and not entirely reducible.** It's the whole build closure, T0 + T1 + T2, about
  1,000 source packages. Decisions 13–16 cut T2 from 2,361 to roughly 700–850 sources; the rest is the real cost of
  self-hosting. It is not waste.

**Stage 0: the glibc reference (no libniji needed).** Do a no-change rebuild of each tier with stock excalibur and
glibc, on the same infrastructure. It serves three purposes:
- it proves the infrastructure works before libniji is involved;
- it gives a baseline per package: whether the package builds and which of its tests pass with glibc;
- it measures build times, so the plan for later tiers rests on real numbers.

Later stages compare to it: a failure that is new on libniji is libniji's or the package's interaction with it, and one
that also happens on glibc is not libniji's. This is the comparison libniji's smoke run uses, scaled up. Stage 0
also covers testing libniji's reference .debs installed alongside glibc in an excalibur VM, which the owner allowed for
testing but not as the shipped design.

**Stage 1: build with libniji swapped into the build environment** (decision 12). The build chroot (trixie with
excalibur over it) gets libniji's *system flavour* (`libc6`, `libc-bin`, `libc6-dev`, version `2.39+niji…`)
installed over glibc's. Every program in it, compilers and apt included, then runs on libniji. Plain `gcc` links against
libniji, and `dpkg-shlibdeps` records dependencies from libniji's symbols file. This builds **T0 and T1**, the packages
that ship, into the `bootstrap` suite. The tools that build them, T2 included, are Devuan's binaries running on libniji:
the host toolchain, in compiler terms.
- **Why not the coexistence wrapper:** `niji-gcc` links inside libniji's own sysroot, so every package that links
  another library would need per-package special handling. The swap needs none, and every build tool that breaks on
  libniji is a libniji bug found early, which is the point of the exercise.
- **Blocking bugs are expected and are the point:** each distinct one becomes an issue on duskglow/libniji and waits
  for its fix (the first: libstdc++ refused by the loader, which stops apt).
- **The gate:** every built ELF object must use libniji's interpreter, may need no `GLIBC_2.40`/`GLIBC_2.41` version
  node and no `libmvec`, and nothing may be static unless the package is meant to be.
- **Headers:** until libniji's own headers exist, stage 1 compiles with excalibur's glibc 2.41 headers. libniji keeps
  glibc's struct layouts and constants, so the binaries are what libniji promises to run, but three things leak through:
  - `__GLIBC_MINOR__` reads 41, so a configure check can enable a 2.40/2.41 feature;
  - feature-macro redirects and fortify `__*_chk` functions can bind to 2.40/2.41 symbol versions;
  - vectorised maths can call libmvec, which libniji doesn't have.

  So the gate refuses any reference to a `GLIBC_2.40`/`GLIBC_2.41` version node or to `libmvec`. The headers come
  from `yohane-glibc-headers`, a local package built from excalibur's `libc6-dev` (minus what `linux-libc-dev` ships).
  It lives in the `bootstrap` suite only and is never shipped.
- **Stage 1 is a throwaway.** Nothing built with glibc's headers ships. Stages 2 and 3 rebuild everything once
  libniji's headers exist. Issues filed from stage 1 describe behaviour (what glibc does, what libniji does) and never
  quote glibc header text, because libniji is a clean-room implementation.
- **Tests:** each package's own build-time tests run, now on libniji, and are compared with the stage 0 baseline. A
  test failure is recorded as a finding; the package is then built once more with `nocheck`, so the bootstrap can
  proceed. This is an explicit fallback with the first result kept, not a retry. `stage1` build profiles are used where
  a source defines them.
- **Needs from libniji:** items 1–4 of section 7, plus working C++ (`libstdc++`) and, for packages that need root to
  build, `LD_PRELOAD` (fakeroot). Stage 1 doubles as libniji's planned swap smoke test (SL-SWAP-SMOKE).

**Stage 2: no host tools.** The build chroot holds only Yohane-built packages and libniji's `libc6` family; no Devuan
binary that links libc is used. So T2 must be built first: in stage 1's environment, with the bootstrap profiles and
trims of decisions 15–16. Then T0 + T1 + T2 are rebuilt in dependency order inside the stage 2 chroot. Results go to
`unstable`.

**Stage 3: the fixpoint** (stages 3 and 4 since decision 28). Stage 3 rebuilds everything in an environment made entirely of stage 2 output, with the `+0yohane1` suffix, into its own archive (`stage3`, its own pool: same versions twice can't share one). Stage 4 rebuilds everything again from stage 3's archive, and is compared with stage 3 as follows.
Originally: rebuild everything once more in an environment made entirely of stage 2 output, then
compare with stage 2 (`diffoscope`, sampled, then all). Any difference is a nondeterminism or a host leftover to
explain. After stage 3, `bootstrap` is deleted, Yohane is self-hosting, and the full pass (documentation, tests,
features restored, ghc) builds on stage 3's tools.

**Snow Halation ships from the stage 3 fixpoint** (decision 18). Stage 1 and stage 2 output is never shipped.

## 5. Tiers

The source count of each tier is computed from the excalibur dependency graph, not estimated by hand. Each tier's
gate is tested in a nested-KVM VM.

| Tier | Contents | Gate |
|---|---|---|
| T0 | Essential + build-essential closure (gcc, binutils, make, dpkg-dev, perl, coreutils, bash, tar, ...) | Builds itself in stage 2 |
| T1 | A base Devuan system: what a default Devuan base install contains (required + important + standard, sysvinit, eudev, kernel, bootloader, networking, apt), plus Yohane's identity packages | **"First light":** a VM boots to a login, runs `apt update`, and builds hello world, with no glibc on the system. **This is the scope of Snow Halation** (owner decision 2). |
| T2 | The build dependencies of T0–T1 not already in them (with decisions 13–16: roughly 700–850 sources) | Built for stage 2; Yohane rebuilds itself from its own repository |
| T3 | Common server and developer packages (ssh, web servers, databases, Python/Perl/Rust/Go stacks) | autopkgtest pass rate measured against stage 0 |
| T4 | The rest of `main`, best effort | Failures tracked per package; nothing blocks on T4 |

## 6. Failures and how they are handled

Each failed build or test is classified against its stage-0 baseline:

| Class | Example | Action |
|---|---|---|
| **libniji** | Works on glibc, fails on libniji: missing symbol, wrong behaviour, crash | **Public issue** on duskglow/libniji with a minimal reproducer, and a private note to the libniji coordinator (which Yohane work it blocks, and the workaround). A blocker moves up libniji's queue. |
| **2.40/2.41** | The source needs a function newer than 2.39 | Issue on duskglow/libniji, labelled as a 2.40/2.41 need |
| **Package** | Also fails in stage 0 | Recorded and skipped. Fixed only if a higher tier needs it. |
| **Infrastructure** | Out of space, timeout, flaky mirror | Fixed in Yohane tooling, then retried |

**Patching packages** (owner, 2026-11-15): Yohane patches packages whenever that's what it takes, without hesitation.
The rule is that every change is documented here, so it's always clear what Yohane had to change and why. Patches
aren't sent to Debian or Devuan, unless a bug is egregious.

- **Where:** each patch lives under `packages/<source>/`, with a `README.md` saying what it changes, why, which
  failure it fixes, and (if any) the libniji issue it relates to.
- **libniji bugs:** a bug in libniji is still fixed in libniji. A package patch that works around one is a stopgap. It
  links the issue and is dropped once libniji fixes it.
- **Deliberate deviations:** departing from glibc's documented behaviour remains an owner decision.

## 7. What Yohane needs from libniji

In order of need: items 1–4 gate stage 1, and 5–7 gate stage 2 and first light. Almost all of it is libniji's planned
"system-libc" work: see `plan/system-libc.md` in duskglow/libniji (branch `next`), and its scan of excalibur in
`results/system-libc-scan-2026-11-14.md`. Status as of 2026-11-15:

| # | Need | libniji's status |
|---|---|---|
| 1 | **Start-up soname search** and the `dlclose` fix (the snapshot) | In flight |
| 2 | **Standard install paths, laid out as glibc's `libc6`**: PT_INTERP `/lib64/ld-linux-x86-64.so.2` resolves (merged-/usr, multiarch libdir); `libc.so.6`, `libm.so.6` and the companion sonames | Planned (layout ruled; work continuing). `libpthread`, `libdl`, `librt`, `libutil`, `libanl` exist as placeholders, their symbols in `libc.so.6` as in modern glibc. `libresolv`, `libBrokenLocale`: in flight. **No `libnss_*` modules:** NSS `files` and `dns` are built into libc. |
| 3 | **Development files** as `libc6-dev`: CRT objects, `libc.so` script, `libc_nonshared.a`, static `libc.a`, **libniji's own headers** | Everything but the headers exists or is in flight. **Headers are the long pole** (large, split by spec section); stage 1 works around them (section 4). |
| 4 | **dpkg `symbols` and `shlibs`** for `libc6`, generated from libniji's ABI tables | Planned. Each `GLIBC_2.x` symbol's minimum version is `2.x`, so a rebuilt package depends on the version node it actually uses. |
| 5 | **`libc-bin` tools:** `ldconfig` first (dpkg triggers run it on every library install), then `getent`, `getconf`, `locale`, `iconv`, `ldd`; `localedef` later | `ldconfig` in progress; the rest planned. First light needs only `C.UTF-8`, which is built in, so `localedef` can come after. |
| 6 | **Package versions** that sort correctly against excalibur's `libc6 (>= 2.x)` dependencies | **Settled:** `<abi>+niji<YYYYMMDD>.<n>-<rev>`, no epoch; `<abi>` stays 2.39 until GLIBC_2.41 is complete. `2.39 < 2.39+niji… < 2.40`, so every dependency up to 2.39 is met and every 2.40/2.41 one is honestly not. A hand-written `(>= 2.40)` or `(>= 2.41)` is either a real need (issue) or a conservative bump (a Yohane patch). |
| 7 | **Runtime data** | **No gconv modules** (iconv's codecs are built in). `C`, `C.UTF-8` and `POSIX` are built in; other locales are compiled from Devuan's data by libniji's `localedef`. NSS `files` and `dns` are built in; `nsswitch.conf` and `gai.conf` ship with `libc-bin`. Yohane's default `nsswitch.conf` uses `files`, not `compat`. |
| 8 | **2.40/2.41 functions** | One issue per need. libniji's scan found no excalibur package needing 2.40 and 37 needing 2.41. |

**What follows for Yohane:**
- **Packages that can't work with libniji are dropped.** These are the ones that use `GLIBC_PRIVATE` (libnss-db,
  unscd, wcc, zzuf); libniji exports none. `nscd`/`unscd` are dropped anyway: libniji has its own name-service cache.
- **The `compat` NSS service and external NSS modules (LDAP, mDNS) come later**, so Snow Halation uses `files` and
  `dns` only.
- **`tzdata` needs `zic` only when rebuilt.** It's `Architecture: all`, so Yohane imports it (decision 1) and doesn't
  wait for libniji's `zic`.

## 8. Storage and housekeeping

The owner asked that Yohane clean up after itself, because array space is finite.

- **Build trees** go in build scratch, one directory per build (or on local disk for sources too large for it). They are
  deleted when the build ends, pass or fail. A failed build keeps only its log.
- **Logs:** compressed, in Yohane storage. Each package keeps its latest log and its latest failure log; all others go
  after 30 days.
- **The repository** keeps the current version of each package and the one before it. `reprepro` removes
  superseded files. `yohane-bootstrap` is deleted after stage 3.
- **Chroot tarballs and VM images:** only the current one per stage or tier and the previous one.
- A weekly usage report per directory in Yohane storage goes to the owner whenever growth is unexpected.
- Yohane storage holds only packages, logs and image files. Anything whose file ownership matters (chroots, unpacked
  rootfs trees) stays on the build hosts' local disks.

## 9. Testing

- **Build-time tests** of every package from stage 2 on, compared with the stage-0 baseline. "Fails on libniji, passes
  on glibc" is the primary signal for libniji issues.
- **autopkgtest** with the QEMU backend in nested KVM, for T1–T3.
- **Image boot test** for every `yohane-testing` update: build a rootfs with `mmdebstrap` from the repository, make a
  qcow2 image, boot it, and run a fixed checklist (init reaches its runlevel, login, networking, `apt update`, install a
  package, compile and run hello world, `ldd` on a sample shows no glibc). It runs again after each libniji snapshot.
- **Results** go to a status page, built later.

## 10. Source repositories

Yohane's sources are public on **GitHub** (owner decision 6). Coordination with libniji and anything about the private
infrastructure stay in the owner's private coordination repository.

One repository to start, **`duskglow/yohane`**:
- `docs/`: this document and later operating notes.
- `tools/`: the scheduler, build and import scripts, image builder, test checklists.
- `tiers/`: tier definitions (seed package lists; the closures are computed).
- `packages/<source>/`: Yohane's changes to Devuan sources (section 6), one directory per source.
- `packages/` also holds Yohane's own packages.

**What makes it Yohane rather than Devuan** (owner decision 2: minimal changes):
- `base-files`: `os-release` with `ID=yohane`, `ID_LIKE="devuan debian"`, `NAME="Yohane Linux"`,
  `VERSION_CODENAME=snowhalation`, plus `/etc/issue` and `/etc/debian_version`.
- `yohane-keyring`: the archive key.
- apt sources pointing at the Yohane repository.
- libniji's `libc6` family in place of glibc's.

Nothing else is renamed or rebranded.

`packages/` can split into its own repository later if it grows. libniji issues are filed on duskglow/libniji.

## 11. Milestones

| | Milestone | Needs | Done when |
|---|---|---|---|
| **M0** | Infrastructure | Build tooling installed on the hosts; HTTP serving of Yohane storage | sbuild, repo, signing, scheduler and the VM boot test work end to end on a stock excalibur package set |
| **M1** | Stage 0 | M0 | T0+T1 rebuilt with glibc; per-package build/test baselines and timings recorded |
| **M2** | libniji snapshot in Yohane | libniji snapshot | Reference .debs imported and verified; tested alongside glibc in an excalibur VM; first issues filed |
| **M3** | Stage 1 | libniji items 1–4 | T0 built against libniji, `check-elf` clean, in `yohane-bootstrap` |
| **M4** | Stage 2: first light | libniji items 5–7 | T0 rebuilt in itself; T1 VM boots with no glibc and passes the checklist |
| **M5** | Snow Halation | M4 | Stage 3 matches stage 2; T2 complete; Yohane rebuilds itself; first published image |
| **M6+** | Breadth | | T3, then T4, with pass rates tracked against stage 0 |

M0 and M1 don't depend on libniji and can start at once. They also produce the baseline that every later libniji
report rests on.

**Tooling for M0:**
- Build hosts: `sbuild`, `mmdebstrap`, `uidmap`, `devscripts`, `dose-builddebcheck`, `botch`, QEMU with OVMF,
  `autopkgtest`, `diffoscope`, `zstd`, and access to KVM.
- Coordination host: `reprepro`, `gnupg`, `sqlite3`, `zstd`.

## 12. Future work

Alpha 1 (2026-12-01) is the first public release: the stage 4 fixpoint of the server set as one suite,
`snowhalation`, plus a disk image. Further alphas keep the `snowhalation` name. Work still to come, in no fixed order:

- **An updates tree** (owner, 2026-12-01). Suites beside `snowhalation`, as Debian has `-updates` and
  `-security`, so fixes reach installed systems without republishing the release suite. Section 3's suite names were
  chosen to leave room for these.
- **Automatic update intake** (owner, 2026-12-08). Taking in Debian's and Devuan's updates becomes a pipeline that
  runs without a person unless something breaks: diff the release's sources against excalibur-security/-updates and
  Debian's trixie-security (section 2's daily job, extended to the whole release and to imported binaries such as
  the kernel), queue the rebuilds, regenerate the release sources, refresh the suite, run a standard VM smoke test,
  and report what is ready to publish. Anything unusual stops it for a person: a failed build, a Yohane patch that
  no longer applies, a new unsatisfied dependency, a failing test. Publishing stays with the owner. Until then,
  updates are taken by hand (OpenSSL 3.5.10 and kernel 6.12.121, 2026-12-08).
- **Installers, both, in this order** (owner, 2026-12-01 and 2026-12-03). Today Yohane comes only as a disk image to
  write with `dd`, which grows its root partition on first boot (`tools/mkdisk`, `tools/yohane-growroot`).
  1. **Yohane's own small installer, first** (aimed at alpha 2). A UEFI ISO (`tools/mkiso`, sharing `mkdisk`'s GRUB
     EFI code) boots a live Yohane system (Devuan's `live-boot`/`live-config`, a squashfs root) and runs a whiptail
     script: pick a disk, partition it, make the EFI and root filesystems, copy the root in, install GRUB and an EFI
     boot entry, set hostname, root password, network and time zone, reboot; `yohane-firstboot` does the rest.
     Missing from the archive: `live-boot`, `live-config`, `xorriso`, `mtools` (Architecture: all or build-side
     imports), `efibootmgr` and `gdisk` (to build); `mdadm` for RAID later (`lvm2`, `cryptsetup` are in). Tested
     like the image: boot the ISO under QEMU/KVM, install to a blank disk, boot the result.
     **Status: done in alpha 2 (2026-12-08).** `tools/mkiso` (with `mkimage --squashfs`), `tools/yohane-install`
     (whiptail or `--auto`), `tools/yohane-live` and `tools/yohane-install-profile.sh`. Whole disk only: GPT, a
     256 MiB EFI system partition and an ext4 root. Tested under QEMU/KVM both unattended and through its screens
     over the serial console, then by booting the installed system.
  2. **Debian's installer (debian-installer), later.** Its udebs rebuilt on libniji (busybox, cdebconf, partman,
     netcfg, ...), a C library udeb from libniji (a request to libniji), Devuan's installer branded for Yohane,
     and `debian-cd`-style ISO tooling: weeks of work, for preseeding, expert mode and every layout.
  - Both are UEFI-only until BIOS boot (decision 21: `grub-pc-bin`, isolinux/syslinux), and need Secure Boot off
    (no signed shim).
- **Tracking upstream security fixes** (owner, 2026-12-01). The daily job of section 3 ("Following Devuan") isn't
  built yet. Until it is, the snapshot importer's mirror check is the only thing that notices a changed source (on
  2026-12-01 it found Debian's exim4 `+deb13u6`). The job should follow Debian's and Devuan's security and point
  releases, rebuild what changed first, and publish into the updates tree.
- **Scheduled for the next update** (owner, 2026-12-03; decision 36):
  - **The full WebAssembly chain.** LLVM 21's Architecture: all packages (`libclang-rt-21-dev-wasm32`),
    `wasm-tools` if trixie's is too old, `wasi-libc 0.0~git20260129.ec0effd`, then rustc 1.95's Architecture: all
    packages again without `nowasm`, so `libstd-rust-dev-wasm32` is back, and a full test that it works.
  - **Backward compatibility.** Everything built with rustc 1.85 must still build and work with 1.95: rebuild and
    test every source that compiles Rust (`python-cryptography`, `python-bcrypt`, `rpds-py`, `python-maturin`,
    `rust-sequoia-sq`, and any other the release gains), and check that an alpha 1 system upgrades cleanly to the
    update.
  - **A readline for debconf.** The image has only `perl-base`, and the archive has neither
    `libterm-readline-gnu-perl` nor `libterm-readline-perl-perl`, so every package configuration warns that
    debconf's Readline frontend is unavailable and falls back to Teletype. Add `libterm-readline-gnu-perl` to the
    archive and the image (owner, 2026-12-03).
- **Desktops, when they come** (decision 39): X.Org, Wayland (compositors, Xwayland, with elogind/seatd for seats without systemd) and Yohane's own packaging of XLibre, side by side; the installer asks which display server to set up.
- **Yohane's own kernel, later** (owner, 2026-12-08). Built from the latest upstream tree instead of importing Devuan's (Debian's) kernel unchanged, which decision 1 does today. **Why:** newer kernels carry significant performance improvements that would take a long time to reach the LTS series Debian ships, and Yohane isn't bound to that series (owner). It gets its own decision when the work starts. Until then the imported kernel should follow Debian's security updates: The release moved to Debian's 6.12.121 for alpha 2 (2026-12-08), after a boot test.
- **Later, already decided:** BIOS boot (decision 21); ghc and Haskell brought up "the right way" (14); the full
  pass with documentation, tests and optional features (15, 16); reproducible builds, with a fixed build path and
  changelog date (29); the big packages, built on request (24, 25); turning on the shadow stack (23).
- **The next release, `aspire`** (decision 33), after the first full version of Snow Halation.

Done since alpha 1: **libniji as a source package in the archive** (decisions 31, 32 and 35): the release ships
Yohane's own build of it, with its source and the rustc 1.95 that builds it.

## Decisions

The owner's decisions, 2026-11-15.

| # | Question | Decision |
|---|---|---|
| 1 | Rebuild libc-independent binaries? | **No.** `Architecture: all` packages, kernel images and firmware are imported from Devuan after verification ("no point in rebuilding things that don't need to be rebuilt"). |
| 2 | Scope of the first release | **A base Devuan system with the minimal changes needed to make it Yohane instead of Devuan** (tier T1, built and self-hosted through T2). |
| 3 | Signing key custody | **The Yohane coordinator, on the coordination host, for now.** The owner will move the primary key somewhere safe later. |
| 4 | Yohane storage on the coordination host | **Yes**, so publishing and signing happen where the key is. |
| 5 | Serving the repository | **HTTP, from the existing mirror server.** |
| 6 | Where Yohane's sources live | **GitHub** (public). Coordination stays private. |
| 7 | Spelling | **`aqours`**, after the Love Live! Sunshine!! group, everywhere. *Superseded by decision 20.* |
| 8 | Codename | **Snow Halation** for the first release (suite `snowhalation`). |
| 9 | Init system | **Devuan's sysvinit**, chosen for having fewer moving parts. Integration with larger distributions may come later as a separate experiment. |
| 10 | May stage 1 compile with glibc's headers before libniji's own exist? | **Yes, as a throwaway only**, to unblock the short term. Nothing built that way ships; stages 2 and 3 rebuild everything with libniji's headers. |
| 11 | What environment are packages built in? | **Build like Debian, ship like Devuan.** Devuan publishes Debian's own binaries for about 99.7% of its packages, and Debian built them in a full Debian environment. Rebuilding them in a Devuan-only environment caused failures neither project ever sees (build dependencies on systemd parts, Debian vendor checks). So Yohane builds in Debian trixie with Devuan excalibur layered over it, preferring Devuan's packages, and ships Devuan's selection (sysvinit, eudev, no systemd as init). Not shipping systemd still matters for libniji: its name-service modules need loadable NSS modules, and it is the most glibc-dependent PID 1. |
| 12 | How does stage 1 build against libniji? | **Swap libniji's system flavour into the build chroot** (owner, 2026-11-15). Every tool then runs on libniji and plain `gcc` links against it. Blocking libniji bugs are expected and are the point of the exercise: "If there's a blocking bug, then there's a blocking bug, and we need to fix it." |
| 13 | Must binary packages without compiled code be rebuilt? | **No: import any binary package that contains no ELF objects** (owner, 2026-11-15), whatever its declared architecture, checked automatically from the package's contents. It generalises decision 1: nothing in such a package can link a C library. Its main effect is on Debian's `librust-*-dev` crate packages, declared `amd64` but containing only Rust source (931 of the 2,361 T2 sources). |
| 14 | Bootstrap ghc and Haskell on libniji for pandoc-built documentation? | **Not now** (owner, 2026-11-15): the packages that need `pandoc` only for documentation are built with the `nodoc` profile (libavif, libmaxminddb) or patched to allow it (dose3, flac, gssdp, openxr-sdk-source, pmdk, rdma-core, xen), each documented under `packages/`. This keeps ghc and about 260 Haskell libraries off the critical path. **Doing it "the right way" stays a goal:** a later milestone brings up ghc on libniji (also a demanding test of libniji) and then reverts these changes. |
| 15 | Build documentation and tests during the bootstrap? | **No documentation and no T2 tests until the system works** (owner, 2026-11-15: "There is no point in building docs, etc., if the base system doesn't even work, and it just slows things down."). The bootstrap builds with the `nodoc` profile throughout and adds `nocheck` for T2, the packages needed only to build others. T0 and T1 keep their tests in stage 1, because they are the main signal for libniji bugs; a test failure there is recorded and the package rebuilt with `nocheck`. A full pass with documentation and tests follows once the system rebuilds itself. |
| 16 | Build optional features during the bootstrap? | **No: the bootstrap is a minimal subset** (owner, 2026-11-15: "A bootstrap is, pretty much by definition, a subset of a full featured build. The goal right now is just to get a minimal build working with libniji."). Packages whose optional features pull in large build-dependency chains (a GUI, Bluetooth, extra compiler front ends, TeX output, Java bindings) are built without them during the bootstrap: through a Debian build profile where the package defines one, or a small documented patch (`packages/<source>/`, `drop-build-deps`). The full pass, once the system rebuilds itself, builds them with their features; Snow Halation ships only full-pass packages. glibc is never built (libniji replaces it). |
| 17 | How is the bootstrap structured? | **Like making a compiler self-hosting** (owner, 2026-11-15: "That framing does match my intent… it may not be entirely reducible."). Stage 1 builds what ships (T0 + T1) with Devuan's binaries as the host toolchain, running on libniji. Stage 2 uses only Yohane-built packages, so T2 (the build-only tools) is built for it. Stage 3 rebuilds and checks the fixpoint. See section 4. |
| 18 | Which build of Snow Halation ships? | **The stage 3 fixpoint** (owner, 2026-11-15: "After stage 3 is fine. We want to do this right."). Stage 1 and 2 output never ships. |
| 19 | How is the distribution branded? | **The full name, "<name> Linux", wherever it is branded** (owner, 2026-11-15): the README, artwork, `os-release` `NAME`, boot and login banners. Technical prose may use the short name. Identifiers are lower case. The README carries a non-affiliation notice. |
| 20 | Rename | **Aqours → Yohane Linux** (owner, 2026-11-15), before any release. "Aqours" is the group's own name; Yohane is also the ordinary Japanese form of John. Everything branded or installed was renamed (`ID=yohane`, keyring, version suffixes, archive labels, this repository). The build hosts' working directories keep their old paths; they are infrastructure, never seen on an installed system. |
| 21 | 32-bit x86 boot platforms (BIOS, ia32 UEFI) | **UEFI-only for now** (owner, 2026-11-16). GRUB's 32-bit platforms need gcc-multilib, which needs a 32-bit C library; libniji is 64-bit only. amd64 builds only 64-bit UEFI (packages/grub2). BIOS boot is a later milestone: GRUB needs 32-bit code generation, not a 32-bit libc. Multilib is dropped everywhere (ncurses, readline, zlib via nobiarch; elfutils, gcc-14 patched). |
| 22 | Executable stacks | **Ask libniji for a tunable** (owner, 2026-11-20). libniji refuses objects whose `PT_GNU_STACK` asks for an executable stack (its COMPAT-19), which breaks gcc trampolines (nested C functions, gfortran internal procedures passed as arguments). The owner chose a libniji tunable over heap trampolines in our gcc or accepting the refusal. libniji's system-wide form is an allowlist: vendor fragments in `/usr/lib/niji/execstack.d/`, admin overrides in `/etc/niji/execstack.d/`, exact resolved paths, root-owned, ignored for setuid programs. Yohane scans for objects that need an executable stack at stage 2 and in the full pass and sends libniji the list (stage 1, 2026-11-20: none in 856 packages). |
| 23 | CET marking of the C library's start files | **Keep it: Yohane ships IBT/SHSTK-marked start files, unlike Debian** (owner, 2026-11-21: "a very good reason to deviate from debian ... a miss or a deliberate compromise on debian's part"). libniji's `crt1.o`, `Scrt1.o`, `crti.o` and `crtn.o` carry the x86 CET properties, so a program whose own objects are all built with `-fcf-protection` (Debian's default) is marked IBT and SHSTK; Debian's unmarked start files clear the marking for every program. Build probes that see a CET-capable toolchain may turn on stricter checks (zstd's `-z cet-report=error`); such packages are patched (packages/libzstd). Enabling the shadow stack at run time is a separate, later decision (libniji's loader doesn't request it yet). |
| 24 | May Yohane change Debian's and Devuan's dependency trees? | **Yes: where they don't make sense, patch them** (owner, 2026-11-24: "while we are using debian and devuan as a base, we are not restricted to what they choose to do. If their dependency tree does not make sense, patch it until it does."). Trims are not limited to build profiles: `packages/<source>/drop-build-deps` (applied by `tools/trimcontrol` in `buildone`), profiles, and patches to `debian/control` or `debian/rules` are all fair, each documented under `packages/`. **Large stacks are built on request, never dragged in** (owner: "We will eventually need the big packages too but it shouldn't be that hard to not include them unless requested"): `tools/heavy-sources` lists them (WebKit, Qt, GTK, GStreamer, ffmpeg, Mesa, openjdk, texlive, golang, Samba/Ceph, ...), and `tools/builddeps` names any that reaches a closure with its chain. Rust and LLVM 19 stay in the bootstrap (apt's `sqv`, and the owner's nijicore). The first batch (2026-11-24) took T2 from 833 sources to 269. |
| 25 | Where is the first finish line? | **An installable server** (owner, 2026-11-24): the stage 3 fixpoint of the trimmed server set; a debootstrap-style install that boots with sysvinit, gets an address by DHCP, accepts ssh and console logins, and runs apt against Yohane's own repository; and on the installed system, `dpkg-buildpackage` rebuilds C, C++, Perl and Python sources. The big packages (browsers, desktops, office suites, ...) are a later phase. After the line: finish, report, and pause before choosing the next phase. |
| 26 | Should Yohane's binaries keep Devuan's version strings? | **No: Yohane versions its own builds** (owner, 2026-11-25: "Yohane is a devuan *based* distribution, but it's not a devuan distribution ... if the suffix will make things easier, we should do that."). Every rebuilt binary from stage 2 on carries the binNMU-style `+yohane1` suffix of section 3 (via sbuild `--append-to-version`; architecture-independent imports keep Devuan's version, as Debian's binNMUs do). It ends a class of bugs found in stage 1: apt treats Yohane's and Devuan's builds of the same version as one package, or as interchangeable, so neither pinning nor resolution can tell them apart. |
| 27 | How bound is Yohane to Devuan's and Debian's choices? | **Not at all: they are a seed** (owner, 2026-11-25: "Think of Devuan like a 'copy on write' filesystem. It's providing us with a seed. But we can modify that seed as much as we want to get the results we want. ... there is absolutely no reason we should be constrained to *any* of their architectural decisions. We might choose to go along with some of them for convenience, but that's a choice, not a requirement."). Yohane starts from Devuan's and Debian's packages because that is the fastest way to a working system, and a from-scratch redo may come later. Where one of their choices gets in the way (versions, vendor, dependency shapes, packaging layout, defaults), Yohane changes it and documents the change (`packages/<source>/`, or here). Following them is a convenience to weigh, never a reason on its own. Decisions 11, 24 and 26 are instances. |
| 28 | Which suffix do Yohane's own builds carry? | **`+0yohane1`, from stage 3 on** (owner, 2026-11-29, amending 26). `+yohane1` sorts above Debian's later updates of the same version: `1:4.17.4-2+deb13u1+yohane1` < `1:4.17.4-2+yohane1`, because where the two first differ `d` sorts before `y`. Found when shadow's security update was silently skipped by reprepro; installed systems would never have upgraded to such an update either. `+0yohane1` sorts like Debian's binNMU `+b1`: above the plain version, below every `+debNNuM` update. Stage 2 keeps `+yohane1` (its builds are published). Because the suffix changes the bytes, stage 3 (built from stage 2, into its own archive) can't be compared with stage 2; **stage 4** rebuilds everything from stage 3's archive and is compared with stage 3, and the fixpoint ships. |

| 29 | Must stages 3 and 4 be byte-identical? | **No: accepted as the fixpoint without byte-identity** (owner, 2026-11-30: "what we really want is for programs to work properly and not fail"). Of 1,294 differing packages, 1,225 differed only in the random build path and the build-time changelog date (the code was identical); the rest came from stage 3 being compiled by stage 2's compiler (version strings, static runtime objects) and one PNG timestamp. Reproducible builds are a later improvement. |
| 30 | When is it released? | **Now, as an alpha** (owner, 2026-11-30: "Once the branding's right and we have an installable image, I see no reason not to make it available, with the proper expectations."). "Yohane Linux 0 alpha 1 (snowhalation)", `VERSION_ID=0`, at `apt.yohanelinux.com`: one suite, `snowhalation`, with full source packages, and a disk image in `images/`. libniji's source package is a to-do, not a blocker. |
| 31 | libniji's source package needs a newer Rust than trixie's 1.85 | **Package whatever toolchain it needs** (owner, 2026-11-30: "this does fit square into the 'this is debian/devuan based, not a port' ethos - so whatever we end up needing to do, we do."). libniji needs rustc 1.95, which builds against LLVM 21; both come from Debian sid's sources. |
| 32 | How is rustc 1.95 bootstrapped? | **From a seed** (owner, 2026-11-30). Each rustc builds with the release before it, so stage 3 builds Debian's 1.95 source with upstream's 1.94.0 binaries as the seed (`1.95.0+dfsg1-2~ystage0`, made by Debian's own `debian/make_orig-stage0_tarball.sh`, every file checked against the hashes in the signed source), and stage 4 rebuilds the unmodified 1.95 with it. The seed never ships. |
| 33 | Release names | **Alphas stay `snowhalation`; the next release is `aspire`** (owner, 2026-12-01), and work on it starts after the first full version of Snow Halation. |
| 34 | Where do later images go? | **One directory per release under `images/`**, each with its own `SHA256SUMS` and `SHA256SUMS.gpg`, e.g. `images/alpha2/` (owner, 2026-12-01). The images are cached at the edge for a month, so a published file is never replaced; a new release never touches an old release's files, and the install commands keep their file names. Alpha 1 stays at the top of `images/` so its links keep working. |
| 35 | Which libniji packages does Yohane ship? | **Yohane's own build of libniji, from libniji's source package** (owner, 2026-12-03: the stage isn't done until the packages are properly distributed). The `niji` source package goes into Yohane's archive (source-only suite `upstream`) and into the release with its source; the stage 4 driver builds it like any other source, with the `+0yohane1` suffix, so its versions sort above libniji's own debs of the same snapshot, which stay in the `niji` suite for the build roots. The Architecture: all packages (`locales`, `libc-l10n`) keep the source version, as Debian never binNMUs them; they come from the `niji` suite, and our build of them is byte-identical. libniji validated Yohane's build of snapshot 2026-12-02.2 before it shipped (same behaviour for programs). |
| 36 | rustc 1.95's Architecture: all packages | **Built in the stage 4 root, without WebAssembly for now** (owner, 2026-12-03). The indep stage's stage 1 root has neither rustc >= 1.94 nor LLVM 21, so rustc names the stage 4 root (`packages/rustc/indep-root`); Debian's `nowasm` profile leaves out `libstd-rust-dev-wasm32`, whose `wasi-libc` needs LLVM 21's own Architecture: all packages. The full WebAssembly chain and a backward-compatibility rebuild of everything that compiles Rust are scheduled for the next update (section 12). |
| 37 | What is a new image of the same release called? | **A point number: alpha 1.1** (owner, 2026-12-03). Alpha 1.1 is alpha 1 rebuilt from the refreshed `snowhalation` suite (Yohane's own libniji, rustc 1.95), in `images/alpha1.1/` by decision 34. **Alpha 2 is reserved for a more significant upgrade**, such as adding more packages to the release. |
| 38 | Devuan's base packages missing from the release | **Import the Architecture: all ones; leave four out** (owner, 2026-12-03). Compared with Devuan excalibur's priorities, `snowhalation` had every required package and lacked nine important or standard ones, all Architecture: all. Imported (decision 1): `debconf-i18n`, `linux-sysctl-defaults`, `krb5-locales`, `manpages`, `apt-listchanges` with `python3-debconf` (and `python-apt-common`). **Excluded for now:** `reportbug` (it reports to Debian's and Devuan's bug trackers, the wrong place for Yohane's builds), `devuan-keyring` (Yohane signs with its own key), `debian-faq` and `doc-debian` (they describe Debian). |
| 39 | Which display servers does Yohane ship? | **All of them, and the user chooses at install** (owner, 2026-12-06): X.Org (Devuan's default, `xserver-xorg-core`), Wayland with its compositors and Xwayland (as Devuan has them), and **XLibre**, the 2025 fork of the X.Org server, which neither Devuan nor Debian ships, so Yohane packages it itself. No option is removed for "political" reasons; the installer offers the choice. In the owner's words, staying close to Devuan and Debian "does not mean that we cannot make decisions that deviate when appropriate" (cf. decision 27). |
| 40 | What is alpha 2? | **The small installer and a refreshed disk image, published together** (owner, 2026-12-08). No interim image after batch 2: an alpha 1.1 system already gets batch 1 and 2's packages from the archive with `apt`. Alpha 2 comes after the installer (Future work, *Installers*, item 1): its UEFI ISO and a disk image rebuilt from the refreshed `snowhalation` suite, in `images/alpha2/` (decision 34). The image also generates `en_US.UTF-8` and has a readline for debconf. |
| 41 | Which version does a patched source get? | **`<version>+1yohane<N>`** (owner, 2026-12-09, replacing `<version>yohane<N>`). The letter suffix sorted *below* our own `+0yohaneM` rebuild of the same version (dpkg orders letters before `+`): sysvinit, patched for cgroups after its unpatched build had shipped, built as `3.14-4devuan1yohane1+0yohane1`, lower than the shipped `3.14-4devuan1+0yohane1`, so reprepro skipped it silently and apt would never have upgraded to it. `+1yohane<N>` sits just above `+0yohane<M>` (a patch always upgrades a rebuild) and, like `+0yohane`, below every later Devuan/Debian version (`+deb13u1`, a new revision, an NMU, a newer backport), so security updates are never skipped (decision 28's bug). It also sorts above the old `<version>yohane<N>`, so each patched source moves to it at its next build with no downgrade. The first proposal, `<version>+yohane<N>`, failed that check: `+yohane1` sorts above `+deb13u1`. Checked with `dpkg --compare-versions` on a case table (rebuild below patch, patch revisions in order, Debian's later updates above ours, old style below new): 67 of 70 cases right. The three wrong ones are a native package turning non-native (`2.0` to `2.0-1`), which `+0yohane` and Debian's own `+bN` binNMUs get wrong too. help2man's binNMU check (packages/help2man) must also accept `+1yohane<N>` at its next revision. Owner's rule from this: version schemes are checked with dpkg against cases before they are proposed, never reasoned out alone. |
