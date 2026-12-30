---
title: "How far can you trust a customer segment?"
date: 2026-12-30
---

# How far can you trust a customer segment?

"Speedy Samplers." Give a cluster a name like that and it stops being a column of numbers. You can see these people, half-jogging past the sculpture. That is the charm of segmentation and also its trap: the name arrives with a personality that the data may never have contained.

I like segmentation because it sits exactly between measurement and storytelling. So before believing a segment I want to know three things: what went in, what was thrown out, and what would have to happen for the groups to fall apart. Museums offer two nicely different examples.

## Four kinds of visitor from audio guide logs

[Muggleton, Monteath and Yasseri (2025)](https://arxiv.org/abs/2510.27542) clustered audio guide sessions at the British Museum.[^1] Each trip became a list of yes and no: did this visitor play the commentary for this object? Trips that shared many objects counted as similar, and a hierarchical method merged the most similar ones step by step.[^2]

Out came four groups: Committed Trekkers (about 22% of sessions), Leisurely Explorers (about 30%), Targeted Visitors and, smallest, Speedy Samplers.

Now look at what went in. *Which objects*, and only that. Time spent and pace were used to describe the groups afterwards, not to form them. So the method puts two people together because they stopped at the same things. Two equally hurried people who rushed through different wings could land far apart. The labels speak of style; the distances speak of overlap. Those can coincide, but it is something to check.

What was thrown out matters too. Sessions with fewer than three objects or under five minutes were removed as test runs, accidents or errors. Sensible, and it also trims the quickest end of exactly the group later called speedy. One passage of the paper says these people often spent less than 20 minutes and another that they typically disengaged in under 15, so I would hold both figures loosely.

Why four? The authors weighed how stable the merging tree looked and a score called silhouette width,[^3] then picked a solution that was easy to interpret and "aligned with museum intuition". I didn't find the silhouette values in the paper. There is nothing wrong with wanting groups that staff can use. But if intuition helped choose the clusters, the clusters matching intuition is not a second piece of evidence.

## Traveller types read out of reviews

[Candrea and colleagues (2025)](https://doi.org/10.3390/electronics14081637) took another road, with 2,157 TripAdvisor reviews of ten mountain museums. Nobody was clustered. The groups were decided in advance (solo travellers, couples, families, friends, business travellers) and each review was assigned by looking for phrases such as "our children enjoyed", by hand or semi-automatically.

The study reports families valuing child-friendly exhibits, solo travellers looking for depth, and the highest satisfaction among friends and business travellers, although a later section of the paper names couples and friends. These are usable hypotheses. Notice, though, how close the first is to the rule that made the group: someone is filed as family because they mention children, and then families turn out to talk about children's needs. The authors checked automated sentiment against human judgement on 100 reviews, with more than 85% agreement.[^4] That tests the mood score. I found no comparable check of the traveller labels.

Segments defined before you look are easier to explain and harder to surprise you. Segments discovered by clustering can surprise you, and will also hand you groups from data that has none. Neither route excuses the checking.

## What would make me believe a segment

Neither paper prescribes these checks. They are the ones I would run.

**Shake it.** Resample the data and cluster again. Does each group come back? [Hennig (2007)](https://doi.org/10.1016/j.csda.2006.11.025) sets out how to measure this cluster by cluster, which is kinder than one overall score: three groups may be solid while the fourth dissolves.

**Change a choice.** Raise or lower the five-minute cut. Add time per object to the inputs. Try another linkage rule or five groups. If the story survives, good. If Speedy Samplers vanish when the cut moves, they were partly made by the cut.

**Look outside the inputs.** A segment earns its keep when it predicts something it was not built from, such as whether someone returns, or finishes a route next time.

**Ask what you would do differently.** Two groups that would get the same treatment are one group with two names.

A silhouette score helps with neither of the last two. It tells you the groups are tidy, which is not the same as useful.

## What I would test next

With the audio guide data I would split the sessions by month, cluster one part and see whether the other falls into the same shapes. Then I would cluster on pace and duration alone and compare the two maps of the same visitors. Where they disagree is where I would go and watch people, because a log can say that someone stopped after three objects but not whether they were bored, late for lunch or perfectly satisfied.

## References

For Hennig and Rousseeuw I relied on the bibliographic record and standard descriptions of the methods.

Candrea, A. N., Ciobanu, E., Nechita, F., Brătucu, G., Coman, E., Șchiopu, C., & Alexandrescu, M. B. (2025). How do visitors to mountain museums think? A cross-country perspective on the sentiments decoded from TripAdvisor reviews. *Electronics*, *14*(8), 1637. https://doi.org/10.3390/electronics14081637

Hennig, C. (2007). Cluster-wise assessment of cluster stability. *Computational Statistics & Data Analysis*, *52*(1), 258–271. https://doi.org/10.1016/j.csda.2006.11.025

Muggleton, N., Monteath, T., & Yasseri, T. (2025). Beyond demographics: Behavioural segmentation and spatial analytics to enhance visitor experience at the British Museum. arXiv. https://arxiv.org/abs/2510.27542

Rousseeuw, P. J. (1987). Silhouettes: A graphical aid to the interpretation and validation of cluster analysis. *Journal of Computational and Applied Mathematics*, *20*, 53–65. https://doi.org/10.1016/0377-0427(87)90125-7

[^1]: A preprint, marked "under review" when I read it, so not yet peer reviewed.

[^2]: Similarity was measured with the Jaccard index (shared objects divided by all objects either visitor played) and merging used average linkage, known as UPGMA.

[^3]: Silhouette width (Rousseeuw, 1987) asks whether each item sits closer to its own group than to the nearest other group. It runs from −1 to 1.

[^4]: The sample mixed English reviews with translated ones, according to the paper's limitations section.
