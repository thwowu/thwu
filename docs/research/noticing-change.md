---
title: "How do you notice a change before anyone complains?"
date: 2026-12-30
---

# How do you notice a change before anyone complains?

A crash announces itself. The changes that worry me are the polite ones: a number that drifts a little each week, a signal that quietly stops meaning what it used to, a thing that fails and writes nothing down. By the time somebody complains, you are no longer detecting. You are apologising.

Monitoring and alerting is something I work on. The part I enjoy most comes before any alert fires: deciding what "normal" is, and who says so.

## First, compared with what?

The best warning I know is about birds. [Lopes and Silva (2026)](https://doi.org/10.1111/ibi.70156) rebuilt the birdlife of a region of central Brazil from old travel reports, museum specimens and historical literature, and set it beside surveys and citizen science records made after 2010. From 1819 to 1908 the specimens cover 243 species. Comparing then and now, 36 recorded species have disappeared locally, especially birds that need mature evergreen forest, while birds that cope with farmland have moved in.

The paper calls losing sight of this "landscape amnesia". Someone who starts counting today finds plenty of birds and a perfectly stable series. Nothing is wrong, relative to last year.

The same trap, I think, sits inside every rolling baseline. An alert that compares today with the past thirty days learns from whatever happened in those days, including the damage. Slow enough decay becomes the new normal and the chart stays green. My preference is to keep two references: a recent one to catch jumps, and an old, frozen one that somebody has to change on purpose.

## Sudden and slow are different problems

A threshold on today's value is good at cliffs and poor at slopes. For slopes there is an old idea from [Page (1954)](https://doi.org/10.1093/biomet/41.1-2.100): don't judge each point alone, keep a running total of how far the points have strayed from target, and act when the total grows too large.[^1] Ten small misses in the same direction then count as something, even though none would trouble a threshold.

There is also a quieter change, where the inputs look ordinary but their link to the thing you care about has moved. Machine learning calls this concept drift, and [Gama and colleagues (2014)](https://doi.org/10.1145/2523813) survey ways of detecting and adapting to it.[^2] To catch it you eventually need fresh outcomes. Watching inputs alone cannot tell you that a model is now wrong.

## Proxies: the star that says five, the text that says no

Most of the time you watch a stand-in, because the real thing is slow or expensive to see. Star ratings are a favourite. [Abaiyan and colleagues (2026)](https://arxiv.org/abs/2606.25518) checked them against the sentiment of the written review, using 16,156 reviews of Sri Lankan tourist attractions. The two disagreed in 18.6% of cases, and the share depended on the kind of place: 26.3% for museums, 12.8% for national parks.[^3]

Reading the unhappy text pays. [Phan, Nguyen and Nguyen (2025)](https://doi.org/10.32508/stdjssh.v9i4.1091) went through 943 TripAdvisor reviews of a history museum in Ho Chi Minh City, found most visitors satisfied, and drew their recommendations from the comments that weren't.

So an average rating can hold steady while the complaints inside the text change. And the gap is not evenly spread, which means one correction factor won't do for all. A proxy needs its own monitoring: now and then, read a sample and check that the stand-in still stands for something.

Reviews also come only from people who write them. [Candrea and colleagues (2025)](https://doi.org/10.3390/electronics14081637), analysing museum reviews, say plainly that TripAdvisor users do not represent all visitors. My addition: the person who turned round at the door and left may be the most informative case of all, and produces no row. The same goes for a job that never started. "No errors" and "no records" look identical unless something checks that records arrived.

## An alarm that works in the test

Museums have real alarms too, and one paper shows the difference between detecting and alerting. [Wang (2025)](https://doi.org/10.1515/nleng-2025-0158) proposes a fire warning system: wireless sensors, a model that predicts environmental conditions and another that recognises fire from temperature, humidity, smoke and gases. The abstract reports that the indicators tested in actual situations fell within the fire thresholds, and concludes that the system can respond effectively.[^4]

That speaks to whether fires get caught. The abstract says nothing about how often the alarm sounds when there is no fire, and I could not open the full text to see.

Why fuss? Because of a piece of arithmetic that [Axelsson (2000)](https://doi.org/10.1145/357830.357849) applied to computer intrusion detection: when real incidents are rare, the false alarm rate decides whether an alert is worth reading. Suppose, as an illustration of my own, a check runs every hour, the real event happens once a year, the alarm catches it 99% of the time and fires wrongly 1% of the time. That is about 88 false alarms a year against one real one. Nobody stays alert through that. The 89th gets muted, and it might be the fire.

A test set with a generous share of fire examples cannot reveal this, because the lopsidedness of real life is exactly what it removes. I would want to see the system run for months in an ordinary building, counting every false ring.

## The cost lands on a person

An alert is a request for somebody's attention. So before adding one I ask: who receives it, what can they do in the next hour, and what happens if they do nothing? If the answer to the last is "nothing much", it belongs on a dashboard or in a weekly review. If nobody owns it, it is decoration.

I would also count both kinds of error out loud. Loosening a threshold buys quiet with missed events. Tightening it buys coverage with interruptions. Neither is free, and the right trade depends on what a miss costs, which the detector cannot tell you. The studies above come from birds, reviews, fires and intrusion detection, and stitching them into one habit of work is my doing.

## Replaying an old failure

I would take a metric with a known history of trouble and replay it. Run a plain threshold, a rolling baseline and a Page-style running total over the same past, then ask of each: how long before it noticed, and how many times did it cry wolf?

Then I would inject faults on purpose: a gentle decline, a sudden step, and a silent one where rows simply stop coming. My bet is that no single rule catches all three, and I would like to be shown which one I am currently blind to.

## References

I relied on abstracts for Axelsson, Gama, Lopes and Silva, Phan and Wang, and on the bibliographic record and standard descriptions for Page.

Abaiyan, R., Sutharsan, R., Amantha, K., Krishnathas, A., Rauff, A., Sriyathurshan, K., Narasinghe, P., Munasinghe, N., de Silva, N., & Wickramanayake, S. (2026). Fault of our stars: Behavioral drivers of rating-sentiment incongruence. arXiv. https://arxiv.org/abs/2606.25518

Axelsson, S. (2000). The base-rate fallacy and the difficulty of intrusion detection. *ACM Transactions on Information and System Security*, *3*(3), 186–205. https://doi.org/10.1145/357830.357849

Candrea, A. N., Ciobanu, E., Nechita, F., Brătucu, G., Coman, E., Șchiopu, C., & Alexandrescu, M. B. (2025). How do visitors to mountain museums think? A cross-country perspective on the sentiments decoded from TripAdvisor reviews. *Electronics*, *14*(8), 1637. https://doi.org/10.3390/electronics14081637

Gama, J., Žliobaitė, I., Bifet, A., Pechenizkiy, M., & Bouchachia, A. (2014). A survey on concept drift adaptation. *ACM Computing Surveys*, *46*(4), 1–37. https://doi.org/10.1145/2523813

Lopes, L. E., & Silva, R. S. e. (2026). Reversing landscape amnesia: Museum bird collections unearth a lost avifauna in central Brazil. *Ibis*. Advance online publication. https://doi.org/10.1111/ibi.70156

Page, E. S. (1954). Continuous inspection schemes. *Biometrika*, *41*(1–2), 100–115. https://doi.org/10.1093/biomet/41.1-2.100

Phan, N. C., Nguyen, K. B. N., & Nguyen, L. T. M. (2025). Exploring tourist experiences at the Ho Chi Minh City Museum of History via TripAdvisor platform. *Science & Technology Development Journal - Social Sciences & Humanities*, *9*(4), 3132–3143. https://doi.org/10.32508/stdjssh.v9i4.1091

Wang, W. (2025). Museum intelligent warning system based on wireless data module. *Nonlinear Engineering*, *14*(1), 20250158. https://doi.org/10.1515/nleng-2025-0158

[^1]: This is the cumulative sum, or CUSUM, chart. In practice a small allowance is subtracted at each step so that ordinary noise does not pile up.

[^2]: Their survey is about supervised learning, where a model predicts a known kind of outcome.

[^3]: A preprint. It derives the sentiment of the text with a language model, so some disagreement may be the model's mistake and not the reviewer's.

[^4]: I relied on the abstract.
