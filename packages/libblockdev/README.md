Source: libblockdev
Applies-To: 3.3.0-2.1
Kind: bootstrap
Status: active (batch 7, decision 45)

# libblockdev

Yohane builds libblockdev with the `nocheck` profile (`build-profiles`), which drops `pylint` (a test-only build dependency): pylint and its Python dependencies are not in Yohane yet.
The binaries are the same; only the build-time tests are skipped. Restore: delete `build-profiles` when
the test dependency is built or imported.
