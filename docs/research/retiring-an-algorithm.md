---
title: "When should an old algorithm be retired?"
date: 2026-12-30
---

# When should an old algorithm be retired?

Deciding when to stop using something that still runs is a skill, and an underrated one. Everyone agrees a broken method should go. Fine, but when? The hash functions MD5 and SHA-1 make a good test case, because the warnings, the attacks, the rules and the real-world use can each be dated separately. How quickly either one actually disappeared is murkier, since the usage figures are only snapshots.

## "Broken" at what, exactly?

A hash function turns a message into a short fingerprint. Collision resistance means nobody can feasibly construct two messages with the same fingerprint. Preimage resistance means nobody can work backwards from a fingerprint to a message.[^1] You can lose the first and keep the second.

The standards care about the difference. [RFC 6151](https://www.rfc-editor.org/rfc/rfc6151) (2011) says MD5 is no longer acceptable where collision resistance is required, as in digital signatures. For HMAC, a keyed construction used to authenticate messages, it calls replacement less urgent, but advises against MD5 in new designs. And an MD5 checksum used solely to catch errors is still fine.[^2] [RFC 6194](https://www.rfc-editor.org/rfc/rfc6194), from the same year, reports no indication that attacks on SHA-1 extend to HMAC-SHA-1.

## The warnings came early

[RFC 6151 records](https://www.rfc-editor.org/rfc/rfc6151) a collision in part of MD5 in 1996 and full collision pairs in 2004. In 2008 [Sotirov and colleagues](https://www.win.tue.nl/hashclash/rogue-ca/) made the problem hard to shrug off: they forged a certificate authority certificate that common browsers trusted. Of about 30,000 trusted website certificates they had collected, about 9,000 were signed using MD5.[^3]

SHA-1 moved more slowly. A theoretical attack on the full function appeared in 2005. NIST [deprecated SHA-1 in 2011 and disallowed it for digital signatures at the end of 2013](https://csrc.nist.gov/projects/hash-functions).[^4] The first public collision came in 2017, from [Stevens and colleagues](https://shattered.io/static/shattered.pdf). In early 2020 the authors of [SHA-1 is a Shambles](https://sha-mbles.github.io/) reported a stronger kind, a chosen-prefix collision, where the two messages may begin differently.

## People carried on anyway

An [Internet-wide study by Durumeric and colleagues](https://faculty.cc.gatech.edu/~mbailey/publications/imc13_https_final.pdf), scanning from June 2012 to August 2013, found 98.7% of browser-trusted website certificates signed using SHA-1. MD5 was down to 0.54%. Small, but one of those certificates had been issued as late as April 2013, more than four years after the forgery demonstration.[^6]

Why so slow? The 2017 collision paper offers one reason: many in industry were reluctant to replace SHA-1 while an actual collision had seemed impractical. It described SHA-1 as still widely used that year, including for certificate signatures.

What came with teeth were dates set by gatekeepers who could refuse certificates. [CA/Browser Forum Ballot 118](https://cabforum.org/2014/10/16/ballot-118-sha-1-sunset-passed/), passed in 2014, barred certificate authorities from issuing new SHA-1 website or subordinate authority certificates from 1 January 2016. Google announced that [Chrome would stop trusting SHA-1 certificates](https://security.googleblog.com/2016/11/sha-1-certificates-in-chrome.html) from public authorities in early 2017. The protocol itself took longer: [RFC 9155](https://www.rfc-editor.org/rfc/rfc9155) ruled out MD5 and SHA-1 signatures in TLS 1.2 only in 2021, and left HMAC-SHA-1 alone.

## Still not gone

The Shambles authors reported that an older branch of GnuPG still used SHA-1 by default to certify identities, and that 18% of top-level internet domains used SHA-1 signatures to secure the domain name system. In 2026 a [CA/Browser Forum ballot](https://cabforum.org/2026/01/24/ballot-sc097-sunset-all-remaining-use-of-sha-1-signatures-in-certificates-and-crls/) noted that certificates for subordinate authorities carrying SHA-1 signatures still existed. The [adopted requirement](https://cabforum.org/working-groups/server/baseline-requirements/requirements/) called for them to be revoked before 15 September 2026.[^7] NIST has [set 31 December 2030](https://www.nist.gov/news-events/news/2022/12/nist-retires-sha-1-cryptographic-algorithm) for ending SHA-1 in its remaining specified uses.[^8]

## When I would pull the plug

The sources give the history; the advice is mine. Retire an algorithm one use at a time, not by name. Where someone gains by forging a match, a credible theoretical weakness is already the moment to plan and to stop adding new dependants. If you wait for a public demonstration, you will be migrating while the attack is available. Change detection in a data pipeline is different: it only catches accidents, nobody profits from a collision, and replacement can follow ordinary maintenance. Write that assumption down, though, because data that was once internal may later accept input from strangers.

Then find every place the function is used and what property each one relies on, pick a date after which new use is refused, and count what is left. I care most about the count, because a deadline only says what someone intended. "We stopped using it" should also say which kind of stopped: disallowed, no longer issued, refused by software or actually gone.

The question I want to chase next is harder. A hash function fails in a fairly clean way, since someone can either produce a collision in practice or not, while a forecasting or ranking method usually gets worse by degrees. What would a retirement date even look like there? The web certificate story also had a few gatekeepers able to enforce dates. Where nobody can refuse the old method, I would expect retirement to drag on even longer, though these sources do not test that.

## References

CA/Browser Forum. (2014). _Ballot 118: SHA-1 sunset (passed)_. https://cabforum.org/2014/10/16/ballot-118-sha-1-sunset-passed/

CA/Browser Forum. _Baseline requirements for TLS server certificates_. https://cabforum.org/working-groups/server/baseline-requirements/requirements/

CA/Browser Forum. (2026). _Ballot SC-097: Sunset all remaining use of SHA-1 signatures in certificates and CRLs_ (review notice). https://cabforum.org/2026/01/24/ballot-sc097-sunset-all-remaining-use-of-sha-1-signatures-in-certificates-and-crls/

Durumeric, Z., Kasten, J., Bailey, M., & Halderman, J. A. (2013). Analysis of the HTTPS certificate ecosystem. _Proceedings of the Internet Measurement Conference_. https://doi.org/10.1145/2504730.2504755

Leurent, G., & Peyrin, T. (2020). _SHA-1 is a shambles_ (project page). https://sha-mbles.github.io/

NIST. (2022). _NIST retires SHA-1 cryptographic algorithm_. https://www.nist.gov/news-events/news/2022/12/nist-retires-sha-1-cryptographic-algorithm

NIST Computer Security Resource Center. _Hash functions_. https://csrc.nist.gov/projects/hash-functions

Polk, T., Chen, L., Turner, S., & Hoffman, P. (2011). _Security considerations for the SHA-0 and SHA-1 message-digest algorithms_ (RFC 6194). https://www.rfc-editor.org/rfc/rfc6194

Sotirov, A., Stevens, M., Appelbaum, J., Lenstra, A., Molnar, D., Osvik, D. A., & de Weger, B. (2008). _MD5 considered harmful today: Creating a rogue CA certificate_. https://www.win.tue.nl/hashclash/rogue-ca/

Stevens, M., Bursztein, E., Karpman, P., Albertini, A., & Markov, Y. (2017). _The first collision for full SHA-1_. https://shattered.io/static/shattered.pdf

Turner, S., & Chen, L. (2011). _Updated security considerations for the MD5 message-digest and the HMAC-MD5 algorithms_ (RFC 6151). https://www.rfc-editor.org/rfc/rfc6151

Velvindron, L., Moriarty, K., & Ghedini, A. (2021). _Deprecating MD5 and SHA-1 signature hashes in TLS 1.2 and DTLS 1.2_ (RFC 9155). https://www.rfc-editor.org/rfc/rfc9155

Whalley, A. (2016). _SHA-1 certificates in Chrome_. Google Online Security Blog. https://security.googleblog.com/2016/11/sha-1-certificates-in-chrome.html

[^1]: NIST's [hash functions page](https://csrc.nist.gov/projects/hash-functions) also defines a third property, second preimage resistance: finding another input with the same hash as a given one should be infeasible.

[^2]: RFC 6151, sections 1 and 2. It adds that any protocol using MD5 should state what security it expects from it.

[^3]: This is in the authors' account of which authorities still used MD5. They also report that RapidSSL had issued 97% of those MD5 certificates. The sample came from one week of web crawling.

[^4]: "Deprecated" and "disallowed" are separate stages. The dates here concern NIST's guidance, which does not by itself bind every user of the function.


[^6]: Table 10 and the accompanying text. The table and text give slightly different MD5 counts. The 2008 sample above was gathered differently, so the two shares are not a strict trend. Neither covers uses outside web certificates.

[^7]: SC-097 appears in the requirements' revision history as adopted in February 2026. A revocation deadline does not show that every such certificate was revoked, and I found no count.

[^8]: A [draft revision of SP 800-131A](https://csrc.nist.gov/pubs/sp/800/131/a/r3/ipd), published in 2024, proposes a retirement schedule. It is a draft.
