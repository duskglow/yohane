Source: rsyslog
Applies-To: excalibur
Kind: release (decision 30)
Status: restored 2026-12-25 (100% unpatched; all optional plugins restored including Kafka, RELP, liblognorm/mmnormalize/mmkubernetes, and CZMQ)

# rsyslog

All optional plugin libraries (`librelp`, `liblognorm`, `librdkafka`, `czmq`, MongoDB, SNMP)
are now in Yohane's archive. `rsyslog` builds 100% unpatched. `keep-plus1` and `revision: 2`
(`8.2504.0-1+deb13u2devuan1+1yohane2`) remain only for upgrade ordering above `+1yohane1`.
