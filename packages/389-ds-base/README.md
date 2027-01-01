Source: 389-ds-base
Applies-To: excalibur
Kind: build-fix
Status: active

# 389-ds-base

**Problem.** Four Rust plugin crates (`slapi_r_plugin`, `pwdchan`, `librnsslapd`, `librslapd`) carry `#![deny(warnings)]`, which fails under Yohane's Rust 1.95 toolchain on the newer `mismatched_lifetime_syntaxes` lint.

**Change.** Comment out `#![deny(warnings)]` in those four `lib.rs` files. Also sets `indep-root` to `stage4` so `389-ds`, `python3-lib389`, and `cockpit-389-ds` are built at the matching `+1yohane1` source version.
