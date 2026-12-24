Source: ust
Applies-To: 2.13.9-1
Kind: bootstrap-profile
Status: restored 2026-12-23 (full build with Java JNI/agent)

# ust

LTTng Userspace Tracer (`liblttng-ust-dev`), built for Qt 6 (`qt6-base` and `qt6-declarative`).

**How:** `build-profiles` sets Debian's `nojava` profile, which skips the Java JNI/agent packages
(`default-jdk <!nojava>`, `javahelper <!nojava>`, `liblog4j1.2-java <!nojava>`). The C libraries, headers,
and Python agent build unchanged.

**Restore** once OpenJDK is built: remove `build-profiles`.

## Restored (2026-12-23)

Removed `nojava` from `build-profiles` now that OpenJDK 21, `javahelper`, and `liblog4j1.2-java` are in the archive; set `rebuild` to 2.
