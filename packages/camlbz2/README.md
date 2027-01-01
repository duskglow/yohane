Source: camlbz2
Applies-To: excalibur
Kind: build-fix
Status: active

# camlbz2

**Problem.** `debian/control` unconditionally build-depends on `ocaml-odoc` and `override_dh_auto_build` runs `dune build @doc` even when `DEB_BUILD_OPTIONS` includes `nodoc`. That also creates a circular build dependency with `dose3` → `opam` (`opam-installer`) → `ocaml-odoc`.

**Change.** Guard the `dune build @doc` block in `debian/rules` with `ifeq (,$(filter nodoc,$(DEB_BUILD_OPTIONS)))` and drop `ocaml-odoc` from `Build-Depends`.
