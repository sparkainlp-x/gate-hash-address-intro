<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# gate-hash-address-intro

A house needs three things: a name, a door that only opens
with permission, and a fingerprint that shows nothing was
changed in secret.
Une maison a besoin de trois choses : un nom, une porte qui
ne s'ouvre qu'avec permission, et une empreinte qui montre
que rien n'a été changé en secret.

## Credit first

This intro starts from a public rule by **Nicolas Brett**
(2027-01-01, https://masterkey.abacusai.app/):

> "make the address the data and the data of the address"

Thank you, Nicolas. The rule is credited here, at the head,
because the question came from you.

## The three parts, plain words

- **Address = the name of the house.**
  The name can be made from the note itself, so any house
  holding a copy can answer. That is strong for finding
  and for not storing the same note twice.
- **Gate = the door.**
  Who may enter, for what, and until when. Permission can
  expire. Permission can be taken back. A name alone is
  not permission.
- **Hash = the fingerprint.**
  If one letter changes, the fingerprint changes. It proves
  the note was not changed in secret. It does not say who
  may read it.

Together: **gate carries permission, hash carries proof,
address carries the name.**

## What we measured

Full toy, scores and breaks kept:
https://github.com/sparkainlp-x/address-is-data-consent-gate

- Plain address alone: expired notes still served 0.97,
  revoked notes still fetchable 0.90 in the toy.
- With gate and frame: unauthorized served falls to
  0.023-0.025, delivery correct, fresh and authorized
  0.437 vs 0.185-0.191 plain.
- Honest limit, kept: at equal budget the frame does not
  beat location + gate (0.329-0.337) or location + gate +
  hash (0.321-0.324) on raw delivery. Buy gate + hash
  first. Content addressing keeps dedup, any-copy rescue
  under churn, and archive naming.
- Scores: 18/20 + 18/20, then 16/20 + 16/20, then
  13/20 + 13/20, harder repair sets lower, breaks pinned
  in the main repo. Bars were never moved.

## Try it in one minute

```bash
python3 demo.py
python3 -m pytest tests/ -q   # or: python3 tests/test_demo.py
```

The demo shows, in code: same note, same address; changed
note, changed fingerprint; door closed after expiry;
door closed after revocation; identity only on a separate
consented channel.

## Honest limits

Classical toy simulation only. No claim about REGENISIS
cosmology (not evaluated; abstention), any real network,
consciousness, or nature. Zero external replication.
Next step that could change our mind: a consented
community archive pilot, frame vs location + gate + hash
at equal budget, with expiry and revocation drills.

Identity AND consent. No one left behind.
Jean-Francois Brisson, Fredericton, Spark AI NLP.
sparkainlpx.xyz
