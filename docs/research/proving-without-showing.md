---
title: "Can you prove something about data without showing it?"
date: 2026-12-30
---

# Can you prove something about data without showing it?

Much of working with data is getting someone else to believe a number. What if you could do that without handing over what is underneath it? I want to convince you that something about my data is true and keep the data to myself. It sounds like a magic trick. It can be done. I went to the papers to see what such a proof really guarantees and whether it is worth the bill. The cost figures I found are old and tied to particular machines, so read those with care.

## The three promises

The name for this is a zero-knowledge proof. [Goldwasser, Micali and Rackoff (1989)](https://doi.org/10.1137/0218012) described proofs that tell the verifier essentially nothing beyond the fact that the statement is true.[^1] The [ZKProof Community Reference](https://docs.zkproof.org/pages/reference/reference.pdf) asks three things of one. An honest prover with a true statement can convince the verifier (_completeness_). A dishonest prover cannot convince the verifier of a false one (_soundness_). And the verifier learns nothing further from the exchange (_zero knowledge_).[^2]

The reference's example is age: with a signed birth certificate, you can prove you are at least 18 without revealing when you were born.

## What the fine print leaves out

A proof is about the statement as encoded, and nothing wider. The age proof rests on an authority having signed the certificate. Prove that a list of numbers adds up to a total, and you still have not shown that the list is complete or was recorded correctly. If issuer and holder collude, or the holder vouches for itself, the reference notes that the inputs could be spoofed.[^3]

The answer can also give things away. A total over very few people may say a lot about one of them. The Ben-Sasson paper below puts the limit precisely: nothing leaks about the secret input beyond what the output itself leaks.[^4]

## So what does it cost?

Many compact proof systems, often called SNARKs, need a _trusted setup_: public parameters that somebody has to generate honestly. If that trust fails, proofs can be forged.[^5] Other designs skip the setup and pay elsewhere.

[Ben-Sasson and colleagues (2014)](https://www.usenix.org/system/files/conference/usenixsecurity14/sec14-paper-ben-sasson.pdf) used a setup-based system to prove that programs had run correctly. A proof was 288 bytes at 128-bit security and took milliseconds to check. Making it was the slow part, at 100 to 200 milliseconds for each machine cycle of the program.[^6]

[Bulletproofs (Bünz and colleagues)](https://web.stanford.edu/~buenz/pubs/bulletproofs.pdf) need no trusted setup. Showing that a hidden 64-bit number lies in a range took 29 milliseconds to prove and 3.9 to verify, with a proof of 675 bytes. Showing that you know an input to the SHA256 hash function took about 19.5 seconds to prove and 0.75 seconds to verify.[^7]

Neither set of numbers is current, and the two papers should not be raced against each other. What I expect to stay true is that cost depends heavily on what you are trying to prove.

## Good maths, wrong statement

[Chaliasos and colleagues (2024)](https://arxiv.org/pdf/2402.15293) went through 141 vulnerabilities in SNARK-based systems. In the circuit, which is where the statement gets encoded, the most common problem was that it was _under-constrained_. A condition had been left out, so the system could accept something it should reject. The proof system can be perfectly sound and still be vouching for the wrong thing.

The sample is public audit reports, disclosures and bug trackers. It may lean towards bugs that are easier to find, and many had no demonstration that they could be exploited. So it tells us where these systems have gone wrong, not how often.

## Often you only need to hide a few fields

Say someone has already signed a record and you just want to show part of it. [SD-JWT, standardised as RFC 9901](https://www.rfc-editor.org/rfc/rfc9901.html), does that with signatures and salted hashes (the random salt stops people guessing the hidden values), and the holder chooses what to disclose. It cannot work out a new fact from a hidden value, such as "over 18" from a birth date, unless the issuer prepared that claim. It also does not stop an issuer and a verifier who share data from linking a presentation.

## When I would bother

Here I am going beyond the sources. Before proposing a zero-knowledge proof I would want to know that the verifier really does distrust the prover, and that the data must stay hidden from that verifier. Can anyone write the statement down exactly? Is there a trustworthy source for the inputs? Would a wrong or exposed answer cost enough to justify paying specialists to review the thing?

A single "no" probably means something simpler will do. A digital signature shows who vouched for a figure, selective disclosure limits which fields travel, and a published aggregate with small groups suppressed may answer an analytical question. To check completeness and judgement, I would rather have an auditor with access under contract, because a proof over supplied inputs cannot do that.

The case I would take seriously is a narrow, stable statement that many parties need to check while none of them sees the underlying values. Even then, begin with a small trial on the real statement and measure proving time, memory and verification on the hardware that will run it, since published figures will not transfer. Find out who runs any setup, who can change the encoded statement and what happens when a flaw turns up later. The circuit needs review as well as the cryptography. And say in plain words what has been proved and what has merely been assumed.

## References

Ben-Sasson, E., Chiesa, A., Tromer, E., & Virza, M. (2014). Succinct non-interactive zero knowledge for a von Neumann architecture. _23rd USENIX Security Symposium_. https://www.usenix.org/system/files/conference/usenixsecurity14/sec14-paper-ben-sasson.pdf

Bünz, B., Bootle, J., Boneh, D., Poelstra, A., Wuille, P., & Maxwell, G. _Bulletproofs: Short proofs for confidential transactions and more_ (authors' full version). https://web.stanford.edu/~buenz/pubs/bulletproofs.pdf

Chaliasos, S., Ernstberger, J., Theodore, D., Wong, D., Jahanara, M., & Livshits, B. (2024). SoK: What don't we know? Understanding security vulnerabilities in SNARKs. _33rd USENIX Security Symposium_. https://arxiv.org/pdf/2402.15293

Fett, D., Yasuda, K., & Campbell, B. (2025). _Selective Disclosure for JSON Web Tokens_ (RFC 9901). IETF. https://www.rfc-editor.org/rfc/rfc9901.html

Goldwasser, S., Micali, S., & Rackoff, C. (1989). The knowledge complexity of interactive proof systems. _SIAM Journal on Computing_, _18_(1), 186–208. https://doi.org/10.1137/0218012

ZKProof (2022). _ZKProof Community Reference_, version 0.3. Ed. D. Benarroch, L. Brandão, M. Maller & E. Tromer. https://docs.zkproof.org/pages/reference/reference.pdf

[^1]: Page 187 introduces the idea; section 3 defines it formally. The original setting is interactive, with prover and verifier exchanging messages.

[^2]: Section 1.6 of the reference. The guarantees are probabilistic and rest on stated assumptions. A system secure only against computationally limited cheats is strictly an _argument_, though "proof" is common usage. The document describes itself as an incomplete draft.

[^3]: Page 76, in a discussion of credential systems.

[^4]: Page 1 of the paper, where the secret input is called the witness.

[^5]: Pages 21 and 22 of the reference. A group running the setup jointly spreads the trust; the whole group colluding could still forge proofs.

[^6]: Section 5, measured in one thread on a 3.40 GHz Intel Core i7-4770 with 32 GB of memory. The system scaled to 32,000 cycles on that desktop.

[^7]: Section 6, Tables 2 and 3, in one thread on an Intel i7-6820HQ throttled to 2.00 GHz. The running text on page 30 gives 688 bytes for the 64-bit proof, while Table 2 gives 675. The SHA256 case is a 512-bit input, 25,400 gates and a 1,376-byte proof. Verification time grows linearly with circuit size.

