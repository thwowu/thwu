---
title: "What the drawer remembers"
date: 2026-12-30
---

# What the drawer remembers

Show me a drawer full of old things and I want to turn it into a table. One row per thing: what is it, when is it from, who put it there, and what was lying next to it? The first three columns decide what the drawer can remember. The last one lets me ask what goes with what.

## A bird that used to live here

Start with a museum drawer full of birds. Lopes and Silva (2026) wanted to know what used to live on Brazil's Central Plateau, so they gathered 827 specimens from 15 zoological museums, plus 13 observation records from 9 early explorers, dating from 1819 to 1908. They found 243 species, and compared them with about 80,000 citizen science records from after 2010.

The old accounts describe forest and wetland 20 to 30 kilometres wide along the river banks. Today 80.5% of the original vegetation has become farms and ranches. Of 33 species found nowhere else, 21 have gone, at least locally. The specimens even show the Atlantic Forest once reaching deep into the plateau.

Why should this need detective work? Because of shifting baseline syndrome: each new generation accepts the world it grew up in as normal (Soga and Gaston, 2018). The fisheries scientist Daniel Pauly (1995) gave the idea its name. Memory quietly resets the zero point of the chart. A dated, labelled specimen does not reset.

## The drawer at home

Now picture any family drawer: loose photos, receipts, a ticket stub, a label cut off something. This part is my own reasoning rather than a study of families, but I think the same problem applies. The things can easily outlast the people who could explain them.

A photo keeps a face, a coat, a kitchen table. It does not keep the name, the year or why anyone bothered, unless somebody wrote it down. A receipt keeps a date and a price and loses the occasion. In data terms the object survives and the **metadata** does not. Add **provenance**, the record of where a thing came from and whose hands it passed through, and a curiosity becomes evidence. A pencilled note on the back of a photo is a tiny, excellent database.

Labels can rescue a missing date. Harvey (2025) looked at old packaging in archaeological collections at the British Museum. One example: a Boots plastic bag from the Snettisham site could be dated through the brand's own historical archive. The wrapping that nearly everyone throws out turned out to be a timestamp.

Numbers help too. Ginosar and colleagues (2015) assembled 37,921 front-facing portraits from American high school yearbooks, spanning 1905 to 2013, and trained a model to guess when a portrait was taken, with a median error of roughly four to six years. They could also measure smiles spreading over the century. One stiff face tells you little. Thousands of dated ones show what counted as normal, which is exactly what a shifting baseline hides.

The dates are doing the heavy lifting there. Without them you have a very large pile of faces.

## A wall of postcards

The artist Oriol Vilanova has been collecting postcards at flea markets and second-hand shops for over twenty years. For the 2026 Venice Biennale he turned them into *Los restos*, "the remains", an installation in the Spanish pavilion that works as a kind of anti-museum (La Biennale di Venezia, 2026).

A single postcard asks, "Where is this?" A wall of them asks something else: what keeps turning up together? Sunsets and seafronts? Fountains and flower beds? I don't know what his collection would say. But I know how I would ask.

## What goes with what

The method is called association rule mining, introduced for shop transactions by Agrawal, Imieliński and Swami (1993): find rules of the form "if this is in the basket, that tends to be there too". A drawer is a basket that was filled very slowly.

Here is a **completely made-up example**: ten imaginary drawers, invented counts.

- A ticket stub is in 4 drawers, a postcard in 5, and both together in 4.
- A receipt is in 5 drawers, a photo in 8, and both together in 4.

Three numbers describe a rule "if A, then B":

- **Support:** the share of all drawers holding both.
- **Confidence:** of the drawers holding A, the share that also hold B.
- **Lift:** confidence divided by the share of all drawers holding B. Brin and colleagues (1997) called this kind of measure "interest". A lift of 1 means A tells you nothing new about B.

| Made-up rule | Support | Confidence | Lift |
|---|---|---|---|
| ticket stub → postcard | 4 of 10 = 40% | 4 of 4 = 100% | 100% ÷ 50% = 2.0 |
| receipt → photo | 4 of 10 = 40% | 4 of 5 = 80% | 80% ÷ 80% = 1.0 |

The second rule is the sneaky one. "80% of drawers with a receipt also have a photo!" sounds like a discovery. But 80% of *all* drawers have a photo. The receipt has told us precisely nothing. The first rule is different: knowing there is a stub doubles the chance of a postcard, at least in my ten pretend drawers.

## Together is not the same as meaning

Even that lift of 2 does not say *why*. Perhaps a day out produced both the stub and the postcard. Perhaps one drawer is simply where flat paper goes. Perhaps someone tidied up last spring and swept two unrelated decades into the same corner. Lift is the same in both directions, so it cannot tell you which came first, never mind which caused which. And ten drawers is far too few to trust; a few different ones could change the story.

There is a quieter trap too. A drawer only holds what somebody kept, just as a museum drawer only holds what somebody collected. A missing thing may never have existed, or may have gone out with the recycling.

So I treat a rule as a good question, not an answer. The table can tell me that two things keep meeting. To learn what they meant, I need the label, the note on the back, or someone who remembers. If you have a drawer and a person who can still explain it, get the pencil out now.

## References

Agrawal, R., Imieliński, T., &amp; Swami, A. (1993). Mining association rules between sets of items in large databases. *Proceedings of the 1993 ACM SIGMOD International Conference on Management of Data*, 207-216. [https://doi.org/10.1145/170035.170072](https://doi.org/10.1145/170035.170072)

Brin, S., Motwani, R., Ullman, J. D., &amp; Tsur, S. (1997). Dynamic itemset counting and implication rules for market basket data. *Proceedings of the 1997 ACM SIGMOD International Conference on Management of Data*, 255-264. [https://doi.org/10.1145/253260.253325](https://doi.org/10.1145/253260.253325)

Ginosar, S., Rakelly, K., Sachs, S., Yin, B., Lee, C., Krähenbühl, P., &amp; Efros, A. A. (2015). *A century of portraits: A visual historical record of American high school yearbooks*. arXiv. [https://arxiv.org/abs/1511.02575](https://arxiv.org/abs/1511.02575)

Harvey, L. (2025). *Disposable artefacts? Historic packaging and ephemera in archaeological collections at the British Museum*. [https://doi.org/10.13140/RG.2.2.19182.93760](https://doi.org/10.13140/RG.2.2.19182.93760)

La Biennale di Venezia. (2026). *Biennale Arte 2026: Spain*. [https://www.labiennale.org/en/art/2026/spain](https://www.labiennale.org/en/art/2026/spain)

Lopes, L. E., &amp; Silva, R. S. e. (2026). Reversing landscape amnesia: Museum bird collections unearth a lost avifauna in central Brazil. *Ibis*. Advance online publication. [https://doi.org/10.1111/ibi.70156](https://doi.org/10.1111/ibi.70156)

Pauly, D. (1995). Anecdotes and the shifting baseline syndrome of fisheries. *Trends in Ecology &amp; Evolution*, 10(10), 430. [https://doi.org/10.1016/S0169-5347(00)89171-5](https://doi.org/10.1016/S0169-5347(00)89171-5)

Soga, M., &amp; Gaston, K. J. (2018). Shifting baseline syndrome: Causes, consequences, and implications. *Frontiers in Ecology and the Environment*, 16(4), 222-230. [https://doi.org/10.1002/fee.1794](https://doi.org/10.1002/fee.1794)
