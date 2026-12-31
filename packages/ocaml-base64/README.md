Source: ocaml-base64
Applies-To: excalibur
Kind: bootstrap
Status: temporary

# ocaml-base64

**Problem.** `ocaml-base64` build-depends on `libalcotest-ocaml-dev <!nocheck>`, which transitively depends on `opam-installer` (built by `opam`, which depends on `ocaml-base64`).

**Change.** Temporarily build with `nocheck` profile to bootstrap `opam`/`opam-installer`, then drop this profile and rebuild with full tests enabled.
