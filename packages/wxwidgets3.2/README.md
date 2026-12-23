Source: wxwidgets3.2
Applies-To: 3.2.8+dfsg-2
Kind: bootstrap-profile
Status: active

# wxwidgets3.2

Built with Debian's `nocheck` profile (`build-profiles`) because the test suite build-depends on glibc's
`locales-all` (not provided by `libniji`) and `python3-httpbin`. All wxWidgets libraries, headers, and GTK/WebView
bindings build unmodified.
