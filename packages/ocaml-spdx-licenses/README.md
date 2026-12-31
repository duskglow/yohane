Source: ocaml-spdx-licenses
Applies-To: excalibur
Kind: bootstrap
Status: temporary

# ocaml-spdx-licenses

**Problem.** `ocaml-spdx-licenses` build-depends on `libalcotest-ocaml-dev <!nocheck>`, which transitively depends on `opam-installer` (built by `opam`, which depends on `ocaml-spdx-licenses`).

**Change.** Temporarily build with `nocheck` profile to bootstrap `opam`/`opam-installer`, then drop this profile and rebuild with full tests enabled.
