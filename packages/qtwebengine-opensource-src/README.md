Source: qtwebengine-opensource-src
Applies-To: excalibur
Kind: libniji-workaround
Status: active

# qtwebengine-opensource-src

Temporary workaround for https://github.com/duskglow/libniji/issues/69: under `_GNU_SOURCE`, `libniji`'s `<features.h>` does not raise a user-defined `_XOPEN_SOURCE 600` to `700`, causing bundled FlatBuffers' `util.cpp` (`FLATBUFFERS_LOCALE_INDEPENDENT=0`) to disagree with `code_generators.cpp` (`=1`) and fail linking `host/flatc` on `flatbuffers::ClassicLocale::instance_`.

`0001-flatbuffers-xopen-source-700.patch` bumps `util.cpp`'s `_XOPEN_SOURCE` from `600` to `700`.

**Drop** once a `libniji` snapshot fixes https://github.com/duskglow/libniji/issues/69.
