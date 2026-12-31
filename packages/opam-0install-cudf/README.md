Source: opam-0install-cudf
Applies-To: excalibur
Kind: bootstrap
Status: temporary

# opam-0install-cudf

**Problem.** `opam-0install-cudf` build-depends on `libalcotest-ocaml-dev <!nocheck>`, which transitively depends on `opam-installer` (built by `opam`, which depends on `opam-0install-cudf`).

**Change.** Temporarily build with `nocheck` profile to bootstrap `opam`/`opam-installer`, then drop this profile and rebuild with full tests enabled.
