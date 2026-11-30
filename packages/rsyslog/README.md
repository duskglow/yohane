Source: rsyslog
Applies-To: excalibur
Kind: release (decision 30)
Status: drop-build-deps, 0001 active

# rsyslog

Added for alpha 1 (2026-11-30), outside the trimmed bootstrap set, so the release has a syslog daemon. Its core
libraries, libestr and libfastjson, are built for it. Seven optional plugins need libraries Yohane does not build yet,
so they are left out:

| Plugin | Library | Binary package dropped |
|---|---|---|
| ommongodb | libmongoc | rsyslog-mongodb |
| imkafka, omkafka | librdkafka | rsyslog-kafka |
| RELP | librelp | rsyslog-relp |
| omsnmp | libsnmp | rsyslog-snmp |
| imczmq, omczmq | libczmq | rsyslog-czmq |
| mmnormalize, pmnormalize | liblognorm | (part of rsyslog) |
| mmkubernetes | liblognorm | rsyslog-kubernetes |

`drop-build-deps` removes the libraries; `0001-no-optional-plugins.patch` turns the plugins off in `debian/rules`,
drops their binary packages from `debian/control` with their install and README files, and removes
`mmnormalize.so` from `rsyslog.install`. The daemon itself, file, TCP/UDP, kernel-log and the other outputs are
unchanged.

Restore each plugin when its library is built.
