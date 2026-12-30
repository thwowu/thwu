---
title: "When are two records the same person?"
date: 2026-12-30
---

# When are two records the same person?

Same surname, same town, birthdays one digit apart: one person or two? When no trusted identifier settles it, someone or something has to decide. The task is called record linkage, or entity resolution,[^1] and I find it far more interesting than it sounds. It determines whose history gets counted together, so a mistake here travels into every later analysis, and every matching rule buys fewer of one kind of mistake with more of another.

## Rules, or odds?

The straightforward approach is deterministic: join two records if chosen fields agree, or if all but a set number agree. The rules can use similarity measures to cope with misspelt names, and they can be combined. According to [Binette and Steorts](https://arxiv.org/pdf/2008.04443), this is the most common practice.

The other approach weighs the evidence. In the model of Fellegi and Sunter (1969), as [Winkler describes it](https://www.census.gov/content/dam/Census/library/working-papers/2006/adrm/rrs2006-02.pdf), you ask how likely a given pattern of agreement is among true matches compared with true non-matches.[^2] Two records sharing a rare name can then count for more than two sharing a common one. The score gets two cut-offs. Above the upper one is a match, below the lower one is not, and a person reviews whatever lands in between.

Which works better? Binette and Steorts report that empirical studies in epidemiology have consistently favoured probabilistic methods, and they cite further work pointing the same way.[^3] [Harron and colleagues' guide](https://doi.org/10.1093/ije/dyx177) has a striking example, linking mothers' and babies' hospital records in England. An exact-match rule linked 42% of baby records, and adding probabilistic linkage raised that to 98%.[^4] Before getting too excited: more variables were added at the same time, so probability cannot take all the credit. And a higher match rate does not by itself show that the links are right.

The probabilistic model assumes things, too. A common assumption is that, once you know whether two records truly match, agreement on one field tells you nothing about agreement on another. That may not hold, Binette and Steorts note, although in some settings the model still works well.

## Two ways to be wrong

You can join records belonging to different people (a false match), or leave one person's records apart (a missed match). Raise the threshold and you tend to trade the first for the second.

Neither is harmless. In Harron and colleagues' account, false matches often add noise that weakens real associations, while missed matches can shrink the sample or hide events. Nor do the errors have to fall evenly. Their example had few errors overall, yet both kinds were more common for multiple births, among others.[^5] A lovely average can sit on top of a skewed subgroup.

## How do you score it?

Most possible pairs of records are obviously not matches. That makes specificity, the share of true non-matches correctly rejected, a poor guide, because it is easy to look good on it. Harron and colleagues prefer sensitivity (also called recall), the share of true matches found, and positive predictive value (precision), the share of links that are correct.[^6] In their validation these were 98.7% and 99.1%.

People like to squash the two into one F-measure. [Hand, Christen and Kirielle](https://arxiv.org/pdf/2008.00103) note that some researchers question merging such different quantities, and offer a transformed version that is easier to interpret.[^7] Easier to interpret still doesn't tell you which error matters more for your purpose.

All of these need known answers, from fuller identifiers, manual review or synthetic data, and Binette and Steorts warn that labelling errors and the way pairs are sampled can bias the estimates.

There is also a catch with judging one pair at a time. If A matches B and B matches C, grouping them joins A with C, even when that pair looked unlikely. Binette and Steorts note that judging pairs one by one ignores this.

The worked figures here come from one hospital linkage with indirect identifiers, so don't carry them over to other data. Data protection is outside this article; for one part of it, see [Is a hashed email still personal data?](hashed-is-not-anonymous.md). This is not legal advice.

## So, same person or not?

My own answer, which the sources don't give: it depends on what you are about to do with the join. There is no single threshold. A link used to estimate a population total can put up with uncertainty that would be unacceptable for merging two customer accounts or two medical histories, where a false match may expose or mislead.[^8]

Picture a small contest on synthetic data, where the right answers are known, with simple rules going first as the baseline. Can a probabilistic or learned method find more true matches for the same number of false ones? I would report precision and recall separately, break the errors down by subgroup, and read the borderline pairs and large clusters, because that is where the odd things live. Each link would keep its score and rule so it can be undone. Then I would move the threshold both ways and see whether the conclusion survives. If it doesn't, the linkage is part of the finding.

## References

Binette, O., & Steorts, R. C. (2022). _(Almost) all of entity resolution_. arXiv preprint: https://arxiv.org/pdf/2008.04443

Hand, D. J., Christen, P., & Kirielle, N. (2021). F*: An interpretable transformation of the F-measure. arXiv preprint. https://arxiv.org/pdf/2008.00103

Harron, K. L., Doidge, J. C., Knight, H. E., Gilbert, R. E., Goldstein, H., Cromwell, D. A., & van der Meulen, J. H. (2017). A guide to evaluating linkage quality for the analysis of linked data. _International Journal of Epidemiology_. https://doi.org/10.1093/ije/dyx177

Winkler, W. E. (2006). _Overview of record linkage and current research directions_ (Research Report Series, Statistics #2006-2). U.S. Census Bureau. https://www.census.gov/content/dam/Census/library/working-papers/2006/adrm/rrs2006-02.pdf

[^1]: "Deduplication" usually refers to the same problem within a single file.

[^2]: Winkler, section 3.1. The thresholds are set from limits on the error rates that are accepted in advance.

[^3]: Binette and Steorts, section on deterministic approaches. The comparison is their summary of other studies.

[^4]: The exact-match rule used hospital, maternal age, gestational age, baby's sex, birth order and GP practice code. The added variables included admission dates and mode of delivery.

[^5]: Harron and colleagues, Table 1 and the text on comparing linked and unlinked records. Records with missing values were also less likely to link. The authors say whether such differences bias a result depends on what is being estimated.

[^6]: Their guide also cautions against the F-measure when comparing linked datasets of different sizes.

[^7]: The F-measure is the harmonic mean of precision and recall. Their version, F*, is a transformation of it, not an independent measure.

[^8]: These examples are mine. The sources do not rank these uses or set thresholds for them.
