Source: dose3
Applies-To: excalibur
Kind: bootstrap
Status: temporary

# dose3

**Problem.** `opam` (which provides `opam-installer`) depends on `dose3`, while `dose3`'s extra binaries depend on `camlbz2` → `ocaml-odoc` → `opam-installer`.

**Change.** Temporarily build `dose3` with Debian's upstream `pkg.dose3.noextra` profile to bootstrap `opam`/`opam-installer`, then drop this profile and rebuild `dose3` full-featured once `camlbz2` is built.
