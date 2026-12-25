Source: atkmm1.6
Applies-To: 2.28.4-1
Kind: build-fix
Status: active

# atkmm1.6

`gmmproc` unconditionally loads `XML::Parser` via `DocsParser.pm` during source generation,
which is not pulled in under `nodoc`. `0001-xml-parser-unconditional.patch` adds `libxml-parser-perl`
to `Build-Depends`.
