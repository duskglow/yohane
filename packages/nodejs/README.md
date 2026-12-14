Source: nodejs
Applies-To: 20.19.2+dfsg-1+deb13u3
Kind: bootstrap
Status: active (batch 7, decision 45)

# nodejs

Yohane builds nodejs with the `nocheck` profile (`build-profiles`), which drops `pkg-js-tools` (a test-only build dependency): pkg-js-tools is not in Yohane yet, and the test suite takes hours.
The binaries are the same; only the build-time tests are skipped. Restore: delete `build-profiles` when
the test dependency is built or imported.
