Source: qdbm
Applies-To: 1.8.78-13
Kind: bootstrap-profile
Status: active

# qdbm

Built for PHP 8.4's DBA extension (`libqdbm-dev`).

**How:** `build-profiles` sets Debian's `nojava` profile, which skips `libqdbm-java` (`default-jdk <!nojava>`).
The C, C++, Perl, Ruby, CGI, and utility packages build unchanged.

**Restore** once OpenJDK is built: remove `build-profiles`.
