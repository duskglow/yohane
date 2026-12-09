Source: golang-1.24
Applies-To: 1.24.4-1
Kind: bootstrap
Status: active

# golang-1.24

The Go compiler builds only with an existing Go compiler (Go 1.24 needs Go 1.22.6 or later as
`GOROOT_BOOTSTRAP`), and Yohane had none. The owner asked for Go (9 December 2026: Docker, containerd and runc
need it, and Go is a core dependency anyway). Go is bootstrapped from a seed, like rustc (decision 32):

- **Stage 3** builds the seed source `1.24.4-1~ystage0`, in the archive's `seeds` suite. It is Debian's source
  plus one extra orig component, `golang-1.24_1.24.4.orig-goseed.tar.xz`. That component holds Debian trixie's
  own `golang-1.24-go` and `golang-1.24-src` 1.24.4-1, unpacked into one GOROOT (`goseed/`). Each `.deb` was
  checked against trixie's signed `InRelease`, then the `Packages.xz` SHA256, then the `.deb` SHA256.
  `debian/rules` sets `GOROOT_BOOTSTRAP` to `goseed/`, and the `golang-*-go` build dependencies are marked
  `[!amd64]`. The seed's compiler and `go` command are statically linked, so the seed never runs against a C
  library at all. The version sorts below the real one.
- **Stage 4** builds the unmodified `1.24.4-1` with stage 3's Go. That is what the release ships; the seed never
  does.

No patches. The Go library packages Docker's build needs (`golang-*-dev`, source only) are imported, 330 of them
with their dependencies. The import used an exact list, not `mkimported --closure`. The closure would have
imported Debian's builds of packages Yohane builds itself in stage 4 (`libbtrfs0t64`, `golang-go`).
