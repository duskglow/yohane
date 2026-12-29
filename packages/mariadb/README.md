Source: mariadb
Applies-To: excalibur
Kind: bootstrap
Status: fully unpatched since 1:11.8.10+ds-0+deb13u1 (2026-12-29)

# mariadb

Historical bootstrap trim (`default-jdk` / `0001-no-connect-jdbc.patch`) was restored
on 2026-12-23. With the upstream security update to `1:11.8.10+ds-0+deb13u1`, `keep-plus1`,
`revision`, and `indep-root` are retired and mariadb returns cleanly to unpatched `+0yohane1`
with upstream `arch:all` packages from `imported`.
