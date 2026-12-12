Source: scipy
Applies-To: 1.15.3-1
Kind: hold
Status: held for libniji#34 (not in the release)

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
