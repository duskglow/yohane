Source: scipy
Applies-To: 1.15.3-1
Kind: hold
Status: released 2026-12-13 (libniji#34 fixed in 2026-12-13.1); rebuild 2

# scipy

Scientific Python. Yohane builds it in batch 5 (printing and the graphics base, 2026-12-12); fonttools' tests use it.

## Held for libniji#34

scipy built on libniji 2026-12-11.1, but 44 tests in `scipy/stats/tests/test_sampling.py` fail, and only those.
scipy's `MessageStream` collects the UNURAN library's error messages with `open_memstream`. Before the stream is
flushed, it reads them back with `rewind` and `fread`. glibc allows that, and libniji's `fread` returns 0
([libniji#34](https://github.com/duskglow/libniji/issues/34)). As a result, a bad argument to a
`scipy.stats.sampling` method raises `OSError: failed to read messages from buffer` instead of `UNURANError`.

This is a libniji bug, not scipy's. The build is in the archive (test-failed), but the release's update rule
excludes `python3-scipy`, so it doesn't ship (batch rule: hold what libniji blocks, don't work around it).

**Release** once a libniji snapshot fixes #34: requeue scipy (its tests must pass), then drop `python3-scipy` from
the release's stage4 `FilterFormula`.

## Released (2026-12-13)

libniji fixed #34 in snapshot 2026-12-13.1. On it, scipy's whole test suite passes (73,370 passed, none failed;
the 44 `test_sampling.py` failures are gone). The held build is already in the archive as `1.15.3-1+0yohane1`, so this
one is a same-version rebuild (`rebuild` 2): `1.15.3-1+0yohane2`, checked with `dpkg --compare-versions`.
`python3-scipy` is taken out of the release's exclusions when this build is published.
