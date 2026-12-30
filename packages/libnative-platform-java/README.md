# libnative-platform-java

## Dropped build dependency (`default-jdk-doc`)

Drop `default-jdk-doc` (`openjdk-21-doc` is skipped under `nodoc`).

## Skip `javadoc` under `nodoc` (`0001-nodoc-javadoc.patch`)

Avoid running `javadoc` against missing `default-jdk-doc` when building with `nodoc`.
