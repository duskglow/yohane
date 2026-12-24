Source: kf6-ki18n
Applies-To: 6.13.0-1
Kind: bootstrap
Status: active

# kf6-ki18n

`debian/rules` already disables build-time tests (`override_dh_auto_test: :`), while
`debian/control` still lists `locales-all <!nocheck>`. `build-profiles` sets `nocheck`
so the build does not pull in `locales-all`.
