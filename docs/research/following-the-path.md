---
title: "What can a trace tell you about what people did?"
date: 2026-12-30
---

# What can a trace tell you about what people did?

Every event log is a detective story with most of the pages torn out. A device pinged here, a button was pressed there, and from these scraps we write "the user went from A to B and then lost interest". Some of that sentence was recorded. The rest we made up, politely.

Choosing how to record behaviour is the part of data work I find most consequential, because no later cleverness puts back what was never captured. Museums are a good place to compare methods, since researchers there have tried nearly everything: sensors, handheld guides, eye trackers, notebooks and wristbands.

## Five ways of following someone

| Method | One row is roughly | Good for | Cannot tell you | Who is missing |
|---|---|---|---|---|
| Bluetooth sensors | a phone near a sensor, with times | order of areas, length of stay | what was looked at | people without a detectable device |
| Audio guide log | an object played on a guide | which stops, where tours end | anything done without pressing play | non-users of the guide |
| Mobile eye tracking | where the gaze falls | looking and reading, moment by moment | why, on its own | those who don't join the study |
| Human observation | a researcher's note | context, gesture, play | scale | whatever the observer didn't catch |
| Wristband and questionnaire | a signal, an answer, a memory score | effects under a chosen condition | ordinary unwatched behaviour | dropouts, non-volunteers |

The table is my summary. Now the studies behind it.

## Sensors: a path is a string of letters

[Yoshimura and colleagues (2024)](https://arxiv.org/abs/1811.02918) placed seven Bluetooth sensors in the Louvre and collected data on 24 days in 2010.[^1] After cleaning, they had 24,452 unique devices that started and ended at the entrance hall. Each visit became a word: one letter per sensor, in order, such as E-S-E.

The problem with such words is that short ones are bound to be common. So how do you know a long route is a real habit? Their answer is a **random walk** baseline: simulate walkers who pick each next step with equal chance on the same floor plan, then divide the observed frequency of a path by the simulated one. A ratio far above 1 means people take that route much more often than the building alone would suggest. Visits were also cut into ten equal groups by length, to see which paths grow or shrink in popularity with time.[^2]

It is a null model for journeys, and it stops "most common path" from simply meaning "shortest path". Its limits follow from the data. Seven points make a coarse map, "near the sensor" is not "looking at the work", and the baseline's walkers are stranger than any human, so beating them is a low bar.

## Guide logs: richer, and narrower

[Muggleton, Monteath and Yasseri (2025)](https://arxiv.org/abs/2510.27542) had 42,261 anonymised audio guide journeys from the British Museum, recorded from July 2016 to October 2017.[^3] Now a row names an object, so three kinds of analysis open up.

**Transitions.** Turn object plays into room-to-room moves and you get a directed graph, showing the busy loops and where flow thins.

**Sequence against plan.** Where the guide offers a set tour, compare what people did with what was laid out. Only 18% completed a full tour, while 52% started one and abandoned it partway.

**A fitted penalty.** The authors added extra cost to upward stairs in their distance calculation and found that making them count about three times a flat step fitted the flows best.

That last one deserves a raised eyebrow, I think. A weight tuned until the model matches the data will, naturally, match the data. It is a sensible description of the pattern. To call it the price of a staircase, I would want it to predict a floor or a period it had not seen. And everything here describes people who carried a guide, between presses of a button. Silence in the log could be a toilet, a bench or ten happy minutes in front of something with no commentary.

## Eyes: close up, and costly

[Reitstätter, Galter and Bakondi (2022)](https://doi.org/10.1080/10645578.2021.2018251) studied how art museum visitors use labels, with mobile eye tracking, subjective mapping and questionnaires, before and after a collection was rearranged.[^4] They report that everyone read, to very different extents, and that the basic "art, label, art" pattern grew more complex with more text and more people around.

No sensor grid could see that. A gaze trace records the glance down and back. It comes at a price: each participant wears equipment and knows it, and the sample is nothing like 24,000. Pairing the trace with questions is what lets the study say something about memory and interpretation.

## Notebooks: what has no column yet

[Kaneva (2026)](https://doi.org/10.1177/14639491251409813) followed young children, five and under, playing with open-ended materials in an art museum in England, and reports the encounters as vignettes.[^5] A child building or rearranging something is doing a thing that no event schema had a field for. I would not count frequencies from this. I would use it to decide what is worth counting.

## Models trained on traces

Once you have sequences, it is tempting to recommend the next step. [Li and Liu (2025)](https://doi.org/10.4018/IRMJ.385723) train a modified random forest on Rijksmuseum visitor behaviour, using dwell times and movement order, with a penalty for jumpy routes.[^6] They report 98.7% classification accuracy and a gain in *simulated* visitor engagement.

The italics are mine. Simulated visitors are a fine way to debug a recommender, but they behave as the simulation was built to behave. Whether real people enjoy the suggested route is a separate question, and it needs real people.

## Who can be found again

A movement log with no names still has a shape. [De Montjoye and colleagues (2013)](https://doi.org/10.1038/srep01376), working with mobile phone records for one and a half million people, found that four place-and-time points were enough to single out 95% of them.[^7] A museum visit is far shorter and smaller, so the figure doesn't transfer. The warning does: a distinctive path is itself a kind of identifier.

The two large studies say what they did. Yoshimura's team hashed each device address into a different identifier. The British Museum study reports anonymisation and secure storage, and states that participation was voluntary. Hashing protects against casual reading, yet the same token still follows the same device around. I found no discussion of visitor consent in the sensor paper, and I would want to read how people were told.

## Does being followed change the walk?

A sensor in the ceiling goes unnoticed. A wristband does not. [Vasta and colleagues (2025)](https://doi.org/10.1186/s41235-025-00630-9) tested this at an art exhibition in Rovereto. Seventy visitors were randomly assigned: 31 wore a heart rate band and were told their responses would be measured and fed back to them, and 39 wore none.[^8]

Those with the band scored higher on two of the pleasant emotion scales (feeling of beauty and relaxation) and recognised more of the artworks, both soon after and at least six days later. Measurement, it seems, can be part of the treatment.

Read the small print before you generalise. Only 52 completed both sessions, 26 in each group, so more dropped out of the control group. The study was not preregistered. The groups differed in wearing a device, in being told they were monitored, *and* in whether the later feedback was about themselves or about other visitors, and the memory test came after that feedback. The authors themselves note that the novelty of a strange gadget could explain the result, and they propose the comparison that would separate these.

Then there is the detail I enjoyed most. After the visit everyone was told, falsely, that a particular room had been a calm one. Works from that room were remembered better in both groups. The number on the wristband was not doing that.

Is this just the famous Hawthorne effect? Handle the name with care. [Levitt and List (2011)](https://doi.org/10.1257/app.3.1.224) recovered data from the original factory lighting experiments and found the celebrated patterns to be fiction, with only subtler hints of an effect. A [systematic review by McCambridge, Witton and Elbourne (2014)](https://doi.org/10.1016/j.jclinepi.2013.08.015) concluded that taking part in research does change behaviour in some way, but that little is securely known about when, why or how much.[^9] "People behave differently when watched" is a reason to test, not a correction factor.

The setting changes the answer too. [Darda and colleagues (2025)](https://doi.org/10.1038/s41598-025-93630-0) had people rate works either inside one of two museums or on a screen in a lab. Aesthetic experiences were broadly comparable, though museum participants reported gaining more understanding.[^10] A lab result about looking is a result about looking *there*.

## How I would choose

Start with the sentence you want to be able to say, then ask which trace could prove it false. "People use this route" needs order and scale: sensors, with a null model. "People give up on this tour" needs a plan to compare with: guide logs. "People read this" needs eyes. "This made them remember" needs a randomised comparison, with the measuring held equal on both sides.

Then write down who the method cannot see, next to the chart, where it can embarrass you usefully.

The experiment I want is on the gap between methods. Follow one set of consenting visitors with a sensor, a guide log and, for some, an observer. How often does a silence in the log turn out to be real looking? And randomise whether people are told they are tracked, to see whether the route itself moves, something none of these studies measured.

## References

I also relied on abstracts for de Montjoye, Levitt and List, and McCambridge.

Darda, K. M., Gonzalez, V. E., Christensen, A. P., Bobrow, I., Krimm, A., Nasim, Z., Cardillo, E. R., Perthes, W., & Chatterjee, A. (2025). A comparison of art engagement in museums and through digital media. *Scientific Reports*, *15*, 8972. https://doi.org/10.1038/s41598-025-93630-0

de Montjoye, Y.-A., Hidalgo, C. A., Verleysen, M., & Blondel, V. D. (2013). Unique in the crowd: The privacy bounds of human mobility. *Scientific Reports*, *3*, 1376. https://doi.org/10.1038/srep01376

Kaneva, D. (2026). (Re)arrangers, makers and movers: Encounters with loose parts in an art museum. *Contemporary Issues in Early Childhood*. https://doi.org/10.1177/14639491251409813

Levitt, S. D., & List, J. A. (2011). Was there really a Hawthorne effect at the Hawthorne plant? An analysis of the original illumination experiments. *American Economic Journal: Applied Economics*, *3*(1), 224–238. https://doi.org/10.1257/app.3.1.224

Li, K., & Liu, H. (2025). Machine learning framework for adaptive museum tour recommendation and personalized visitor experience. *Information Resources Management Journal*, *38*(1), 1–23. https://doi.org/10.4018/IRMJ.385723

McCambridge, J., Witton, J., & Elbourne, D. R. (2014). Systematic review of the Hawthorne effect: New concepts are needed to study research participation effects. *Journal of Clinical Epidemiology*, *67*(3), 267–277. https://doi.org/10.1016/j.jclinepi.2013.08.015

Muggleton, N., Monteath, T., & Yasseri, T. (2025). Beyond demographics: Behavioural segmentation and spatial analytics to enhance visitor experience at the British Museum. arXiv. https://arxiv.org/abs/2510.27542

Reitstätter, L., Galter, K., & Bakondi, F. (2022). Looking to read: How visitors use exhibit labels in the art museum. *Visitor Studies*, *25*(2), 127–150. https://doi.org/10.1080/10645578.2021.2018251

Vasta, N., Andrao, M., Treccani, B., Isaia, D., & Mulatti, C. (2025). The impact of wearing a heart rate monitoring wristband on museum visitors' memory and emotions: A randomized controlled trial. *Cognitive Research: Principles and Implications*, *10*, 20. https://doi.org/10.1186/s41235-025-00630-9

Yoshimura, Y., Sinatra, R., Krebs, A., & Ratti, C. (2024). Analysis of visitors' mobility patterns through random walk in the Louvre Museum. *Journal of Ambient Intelligence and Humanized Computing*, *15*, 1643–1658. https://doi.org/10.1007/s12652-019-01428-6 (preprint: https://arxiv.org/abs/1811.02918)

[^1]: I read the preprint on arXiv. Device addresses were converted to other identifiers with a hash.

[^2]: The association was measured with Spearman's rank correlation.

[^3]: A preprint, not yet peer reviewed when I read it. Sessions under five minutes or with fewer than three objects had been removed.

[^4]: I relied on the abstract.

[^5]: I relied on the abstract.

[^6]: I relied on the abstract, so I cannot say how the data were split for testing. A random forest combines the votes of many decision trees.

[^7]: In their data, location was recorded hourly at the resolution of the mobile network's antennas.

[^8]: An Amazfit Band 5, a consumer device. The feedback given to participants was invented.

[^9]: The review covered 19 studies, all but one in health research, with very mixed methods.

[^10]: Two preregistered experiments in Philadelphia. The paper does not describe the split between museum and lab as randomised.
