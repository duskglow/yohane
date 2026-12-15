Source: nodejs
Applies-To: 20.19.2+dfsg-1+deb13u3
Kind: bootstrap
Status: active (batch 7, decision 45)

# nodejs

Yohane builds nodejs with the `nocheck` profile (`build-profiles`), which drops `pkg-js-tools` (a test-only build dependency): pkg-js-tools is not in Yohane yet, and the test suite takes hours.
The binaries are the same; only the build-time tests are skipped. Restore: delete `build-profiles` when
the test dependency is built or imported.

**Bootstrap loop:** nodejs build-depends on node-acorn, node-cjs-module-lexer, node-minimatch and node-undici,
which depend on nodejs. `pkg.nodejs.nobuiltin` (Debian's own profile) builds nodejs with its bundled copies
instead, installed as files under the nodejs package rather than taken from those packages. Node works the
same. Rebuild 2 (`rebuild`) drops `pkg.nodejs.nobuiltin`: nodejs is in the archive and the four node-* packages are imported, so nodejs uses them again.
