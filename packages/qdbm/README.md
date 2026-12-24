Source: qdbm
Applies-To: 1.8.78-13
Kind: bootstrap-profile
Status: restored 2026-12-23 (full build with libqdbm-java)

# qdbm

Built for PHP 8.4's DBA extension (`libqdbm-dev`).

**How:** `build-profiles` sets Debian's `nojava` profile, which skips `libqdbm-java` (`default-jdk <!nojava>`).
The C, C++, Perl, Ruby, CGI, and utility packages build unchanged.

**Restore** once OpenJDK is built: remove `build-profiles`.

## Restored (2026-12-23)

Removed `nojava` from `build-profiles` now that OpenJDK 21 is in the archive; set `rebuild` to 2.
