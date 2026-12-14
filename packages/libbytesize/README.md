Source: libbytesize
Applies-To: 2.11-2
Kind: bootstrap
Status: active (batch 7, decision 45)

# libbytesize

Yohane builds libbytesize with the `nocheck` profile (`build-profiles`), which drops `locales-all` (a test-only build dependency): libniji ships `locales`, not the prebuilt `locales-all`.
The binaries are the same; only the build-time tests are skipped. Restore: delete `build-profiles` when
the test dependency is built or imported.
