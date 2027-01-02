Source: ncbi-blast+
Applies-To: excalibur
Kind: libniji-workaround
Status: active

# ncbi-blast+

Temporary workaround for https://github.com/duskglow/libniji/issues/68: `libniji`'s `<resolv.h>` defines `struct __res_state.nsaddr_list[3]` without the `nsaddr` alias for `nsaddr_list[0]`.
`0001-resolv-nsaddr-list.patch` uses `r->nsaddr_list[0]` directly in `c++/src/connect/ncbi_lbdns.c`.

**Drop** once a `libniji` snapshot fixes https://github.com/duskglow/libniji/issues/68.
