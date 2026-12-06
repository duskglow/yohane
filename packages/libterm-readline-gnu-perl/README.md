Source: libterm-readline-gnu-perl
Applies-To: 1.46-1 (excalibur)
Kind: build fix
Status: active

# libterm-readline-gnu-perl

Added in batch 1 of the new packages (2026-12-06), so debconf can use its Readline frontend (it fell back to plain
prompts on alpha 1 and 1.1).

## 0001: fix the examples only when they were installed (0001-examples-sed-only-when-installed.patch)

**Problem.** `debian/rules` overrides `dh_installexamples` and then rewrites the first line of every installed
example with `sed`. Yohane builds with the `nodoc` profile, under which `dh_installexamples` installs nothing, so
the `sed` finds no files and stops the build ("can't read .../examples/*: No such file or directory").

**Fix.** Run the `sed` only when the examples directory exists. A build without `nodoc` is unchanged.

**Restore** when the full pass builds documentation again; the patch is harmless either way.
