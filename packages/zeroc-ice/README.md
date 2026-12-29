# zeroc-ice

## Dropped build dependency (`locales-all`) and Java/Gradle indep trim (`0001-indep-no-gradle-java.patch`)

- `drop-build-deps`: removes glibc-only `locales-all`.
- `0001-indep-no-gradle-java.patch`: omits the optional Java/Gradle packages
  (`libzeroc-ice3.7-java`, `zeroc-icegridgui`) from the `indep` build while
  shipping `zeroc-ice-slice`, `zeroc-ice-all-dev`, and `zeroc-ice-all-runtime`
  version-aligned with the full C++/Python/PHP `stage4` build.
