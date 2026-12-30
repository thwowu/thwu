---
title: "Is a hashed email still personal data?"
date: 2026-12-30
---

# Is a hashed email still personal data?

Swap an email address for its hash and the personal data seems to vanish. It doesn't, if you can still match the hash against a list of addresses. What I really want to understand is how to tell whether a column still identifies people after you have transformed it, and the harder case is someone who holds a keyed token and no key. For that I read the GDPR, two rulings of the EU's top court, regulator guidance and a re-identification study. This covers EU law only, and it is not legal advice.

## You can't unscramble a hash, but you can guess

A hash function is hard to run backwards. It is not secret, though. The same address gives the same output every time, so anyone with a candidate address can hash it and compare.

[Reardon and colleagues (2026)](https://yjolt.org/sites/default/files/reardonegelmanbambergermcgrane_28yalejltech432.pdf) did exactly that with more than six million hashed addresses acquired from data brokers. Using addresses already exposed in data breaches, they recovered 88%. Add password-cracking techniques and they reached 97%.[^1]

Regulators saw this coming. A 2019 paper by the [Spanish data protection authority and the European Data Protection Supervisor](https://www.edps.europa.eu/sites/default/files/publication/19-10-30_aepd-edps_paper_hash_final_en.pdf) concludes that any use of hashing to pseudonymise or anonymise data needs its own analysis of re-identification risk. It also reproduces a passage from the EU cybersecurity agency, ENISA, which generally advises against plain hashing even for pseudonymisation.[^2]

## What the GDPR actually says

Article 4(5) of the [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj) defines pseudonymisation: the data cannot be attributed to a person without additional information, which is kept separately and protected. Recital 26 then says that pseudonymised data which could be attributed in this way relate to an identifiable person. To decide whether anyone is identifiable, you look at all the means reasonably likely to be used, by the controller or by another person. Cost and time count, and so does the technology available, now and as it develops.

The CJEU applied that sort of reasoning in [Breyer (2016)](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62014CJ0582). A changing internet address could be personal data for a website operator that had legal means of getting the missing link from someone else. A means does not count if the law prohibits it or it is practically impossible.[^3]

## The same data, two different holders

[EDPS v SRB (2025)](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62023CJ0413) was about comments that an EU body had coded and passed to a consultancy. The Court rejected the view that pseudonymised data are personal data in every case and for every person.[^4] For a recipient they may not be, if it cannot undo the protective measures and cannot identify people some other way, such as by cross-checking.

That sounds like a way out. It is a narrow one. The body holding the key still had personal data, and its duty to tell people about recipients was judged from its own position, when it collected the data. If the data travel onward to someone who can identify people, they are back in scope.

The case was not about hashes. My guess at how it applies is that a plain email hash rarely gets through this door, because a recipient with its own customer list needs no key.

## Guidance, mostly still in draft

Back in 2014 the Article 29 Working Party, the predecessor of today's European Data Protection Board, published an [opinion on anonymisation techniques](https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2014/wp216_en.pdf). It warned that hashing inputs from a known range can be reversed by trying them all. Salting, which adds a random value that need not be secret, lowers the risk without necessarily removing it.

The Board's [draft pseudonymisation guidelines (2025)](https://www.edpb.europa.eu/system/files/2025-01/edpb_guidelines_202501_pseudonymisation_en.pdf) want the transformation to depend on a secret, for instance in a message authentication code, so that outsiders cannot recompute pseudonyms.[^5] Its [draft anonymisation guidelines (2026)](https://www.edpb.europa.eu/system/files/2026-07/edpb_guidelines_202602_anonymisation_v1_en_0.pdf), written after SRB, assess anonymity from each relevant entity's perspective, and means available through a third party can still count.[^6]

The part of that draft I find most interesting has nothing to do with reversing anything. A person is identifiable if they can be distinguished from others in a way that makes it possible to treat them differently. Picture one of its examples: an advertising supplier that never receives a name or an email address, only pseudonyms, and uses them to link activity across websites and choose adverts. The draft treats those people as identifiable from the supplier's point of view.[^7] So a token nobody can reverse may still be personal data for whoever uses it to single someone out.

## The law may move

The Commission has [proposed](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52025PC0837) writing an entity-by-entity test into the definition of personal data. The [Council's negotiating mandate of October 2026](https://data.consilium.europa.eu/doc/document/ST-14756-2026-INIT/en/pdf) deletes that change and proposes a new article instead, under which pseudonymised data are not personal data for a third party unable to identify the person.[^8] The European Parliament had [not yet adopted a position](https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2025%2F0360%28COD%29) as of 30 December 2026. Neither text is law.

## What I'd do with a column of hashed emails

None of the sources hands you this as a recipe; it is my own judgement. I would treat the column as personal data, with access control, retention limits, deletion on request and a lawful basis, and I would not call it anonymous.

If records have to be joined, use a keyed hash, keep the key away from the people who query the data, and use different keys where datasets should not be linked. That reduces risk. It does not by itself change the legal status, especially for whoever can use the key.

Keeping the key from a recipient may not be enough when they use the token to track or target individuals. Before calling their data anonymous I would want it written down what they have, what they could obtain, whether they can send guesses to the tokenising service, what the contract forbids and who gets the data next. If the job needs no record-level join, send totals, and still look at what the small groups give away.

Take a made-up table, tokenise the email column properly, and count how many people the remaining columns still single out. I suspect the token is the easier half of the problem.

## References

Agencia Española de Protección de Datos & European Data Protection Supervisor (2019). _Introduction to the hash function as a personal data pseudonymisation technique_. https://www.edps.europa.eu/sites/default/files/publication/19-10-30_aepd-edps_paper_hash_final_en.pdf

Article 29 Data Protection Working Party (2014). _Opinion 05/2014 on Anonymisation Techniques_ (WP216). https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2014/wp216_en.pdf

Council of the European Union (2026). _Digital Omnibus: mandate for negotiations with the European Parliament_ (14756/26). https://data.consilium.europa.eu/doc/document/ST-14756-2026-INIT/en/pdf

Court of Justice of the European Union (2016). _Breyer_, C-582/14, EU:C:2016:779. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62014CJ0582

Court of Justice of the European Union (2025). _EDPS v SRB_, C-413/23 P, EU:C:2025:645. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62023CJ0413

European Commission (2025). _Proposal for a Regulation (Digital Omnibus)_, COM(2025) 837. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52025PC0837

European Data Protection Board (2025). _Guidelines 01/2025 on Pseudonymisation_ (version for public consultation). https://www.edpb.europa.eu/system/files/2025-01/edpb_guidelines_202501_pseudonymisation_en.pdf

European Data Protection Board (2026). _Guidelines 02/2026 on Anonymisation_ (version for public consultation). https://www.edpb.europa.eu/system/files/2026-07/edpb_guidelines_202602_anonymisation_v1_en_0.pdf

European Parliament, Legislative Observatory. _Procedure 2025/0360(COD)_. https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2025%2F0360%28COD%29

European Union (2016). _Regulation (EU) 2016/679 (General Data Protection Regulation)_. https://eur-lex.europa.eu/eli/reg/2016/679/oj

Reardon, J., Egelman, S., Bamberger, K. A., & McGrane, L. E. (2026). Anonymity, consent, and other noble lies: An empirical study of the data economy. _Yale Journal of Law & Technology_, _28_ (Symposium Issue). https://yjolt.org/sites/default/files/reardonegelmanbambergermcgrane_28yalejltech432.pdf

[^1]: The authors also report recovering more than half using only precomputed tables of synthetic addresses, without breach data. The figures describe their sample, not every list of hashed addresses.

[^2]: The conclusion is on page 22. The ENISA passage, on page 29, is among the annexed extracts. It allows that hashing may still help security where privacy risks are negligible and the inputs cannot be guessed or easily inferred.

[^3]: Paragraphs 46 to 49. The case was decided under Directive 95/46/EC, the GDPR's predecessor.

[^4]: Paragraphs 76, 77 and 84 to 86, with the information duty at paragraphs 111 and 112. The case arose under Regulation (EU) 2018/1725, which covers EU institutions. The Court set aside the General Court's judgment and referred the case back.

[^5]: Paragraphs 88 and 89. A message authentication code is a keyed one-way function. I found no adopted final version.

[^6]: Executive summary, and paragraph 28 with Example 7. The public consultation was set to close on 30 October 2026; I found no final version.

[^7]: Example 6, on page 11. The pseudonyms there are derived from device fingerprints, not email addresses. This is draft guidance.

[^8]: Proposed Article 25a of the mandate. It also provides that the data remain personal data for a processor acting for a controller.
