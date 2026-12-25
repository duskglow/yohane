Source: glibmm2.4
Applies-To: 2.66.8-1
Kind: build-fix
Status: active

# glibmm2.4

`debian/control` marks `libxml-parser-perl <!nodoc>`, but `gmmproc` loads `XML::Parser`
unconditionally via `DocsParser.pm` during normal source code generation. `0001-xml-parser-unconditional.patch`
removes the `<!nodoc>` profile restriction from `libxml-parser-perl`.
