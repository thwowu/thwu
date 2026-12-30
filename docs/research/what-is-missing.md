---
title: "What is missing when the data looks complete?"
date: 2026-12-30
---

# What is missing when the data looks complete?

A blank cell is the polite kind of missing data: at least it tells you. The rude kind leaves no blank at all. Think of rows never typed in, files thrown away before anyone counted them, or two fields with one name and two meanings. Museums turn out to have all of these, and I doubt they are alone. How do you find something that left no trace in the table?

## The fossils that aren't in the database

Run a query and you get an answer. It looks like any other answer. [Marshall and colleagues (2018)](https://doi.org/10.1098/rsbl.2018.0431) compared museum collections of marine invertebrate fossils from California, Oregon and Washington State with the Paleobiology Database.[^1] The collections held 23 times as many fossil localities as the database did, and nothing in a query result would tell you that. The digitisation the authors propose would record each locality's stratigraphy, geological age and geographic position, with images of representative specimens.

They go further and suggest that the database may record only 3 to 4% of the world's fossil locality information. I would read that as an extrapolation that shows the scale,[^2] not a measurement, because the direct comparison covers one group of organisms in three states.

The wider backlog is large as well. [Sigwart and colleagues (2025)](https://doi.org/10.3897/nhcm.2.148855) cite an estimate of 3.2 billion physical specimens worldwide, less than 10% of them digitised, and forecast full digitisation no earlier than 2071 even in the most optimistic scenario.[^3] Don't add this to the fossil numbers: these count specimens, and that study counts localities.

## Somebody tidied up first

Data can disappear before anyone has a chance to enter it. [Lee (2026)](https://doi.org/10.1007/s10502-026-09560-x) followed 35 student curators and 13 exhibitions over three years and describes two habits: keeping nearly everything, and deleting a lot. Worry about reputation affected what survived.[^4] One participant deleted a rough gallery map that recorded a turning point in the layout. Lee notes a risk of systematic bias if failed attempts go unrecorded.

These were students, and I wouldn't assume professionals do the same without checking. Still, once an exhibition closes, the archive is often its only remaining record. A surviving file may look a lot more orderly than the work ever was.

## Wood, timber, wd

Sometimes everything is there and you still can't find it. Spurina (2025) compared national museum databases in Latvia, Estonia and Finland, where institutions and individuals recorded things differently. "Wooden", "timber" and "wd" may describe one material and never meet in a search result. Field names can match while the values inside them don't.

I suspect this is the easiest gap to miss, since a merged table can have every column filled and still be comparing unlike things. Spurina's remedies include shared standards, open access and better understanding between researchers and technical staff. Without consistent metadata,[^5] the study concludes, such data cannot be aggregated or analysed across countries.

## Five stars, lots of complaints

Summaries drop things. [Abaiyan and colleagues (2026)](https://arxiv.org/abs/2606.25518) compared star ratings with review text across 16,156 online reviews of attractions in Sri Lanka,[^6] from 2010 to 2023. In 18.6% of cases the two were inconsistent. Of 11 types of attraction, museums had the highest rate, at 26.3%: reviews often praised the exhibitions and heritage value while complaining about crowds, prices or facilities. The inconsistent reviews also tended to be longer.

That doesn't make the text right and the stars wrong. You can leave pleased overall and still have a gripe. The rating column just answers a narrower question than the review does. And the text has its own silence, because it comes only from people who chose to write.

## What I would ask of a table that looks full

Counting empty cells won't find any of the above. I would ask what never reached the dataset, what was removed and by whom, whether matching fields mean matching things, and what the summary threw away. Each one needs something outside the table to compare with: the original collection, the working files, the recording rules, the full text.

None of these studies looked at transaction records, sensor readings or customer feedback, and that is where I would like to take the questions next. For a dashboard built on those, my own instinct is to pick a few cases at the source and follow them all the way to the report, then write down which events the system is unable to record, so nobody takes silence to mean that nothing happened. How long would that second list be?

## References

Abaiyan, R., Sutharsan, R., Amantha, K., Krishnathas, A., Rauff, A., Sriyathurshan, K., Narasinghe, P., Munasinghe, N., de Silva, N., & Wickramanayake, S. (2026). _Fault of our stars: Behavioral drivers of rating–sentiment incongruence_. arXiv. https://arxiv.org/abs/2606.25518

Lee, S. (2026). Curatorial data formation in exhibition practice: how archival selection shapes cultural records. _Archival Science_, _26_, Article 40. https://doi.org/10.1007/s10502-026-09560-x

Marshall, C. R., Finnegan, S., Clites, E. C., Holroyd, P. A., Bonuso, N., Cortez, C., Davis, E., Dietl, G. P., Druckenmiller, P. S., Eng, R. C., Garcia, C., Estes-Smargiassi, K., Hendy, A., Hollis, K. A., Little, H., Nesbitt, E. A., Roopnarine, P., Skibinski, L., Vendetti, J., & White, L. D. (2018). Quantifying the dark data in museum fossil collections as palaeontology undergoes a second digital revolution. Biology Letters, 14(9), 20180431. https://doi.org/10.1098/rsbl.2018.0431

Sigwart, J. D., Schleuning, M., Brandt, A., Pfenninger, M., Saeedi, H., Borsch, T., Häffner, E., Lücking, R., Güntsch, A., Trischler, H., Töpfer, T., Wesche, K., & Collectomics Consortium. (2025). Collectomics – towards a new framework to integrate museum collections to address global challenges. _Natural History Collections and Museomics_, _2_, 1–20. https://doi.org/10.3897/nhcm.2.148855

Spurina, Maija. (2025). Digitization of Museum Objects and the Semantic Gap. Heritage. 8. 369. 10.3390/heritage8090369.

[^1]: The authors call undigitised fossil data held by museums "dark data". They also note that manually compiled datasets are laborious to build and omit much information.

[^2]: An extrapolation extends a pattern observed in one set of cases to cases that were not observed.

[^3]: The next estimate from the same forecasting model is 2118. The paper's proposal, called collectomics, treats each specimen as a node of linked information; how the work would be funded is not addressed.

[^4]: Not every removal was about appearances. Some messages containing private phone numbers and sensitive conversations were removed for ethical reasons and to keep artists' trust.

[^5]: Metadata is data that describes other data: for a museum object, fields such as material, date or place.

[^6]: The paper is posted on arXiv, a repository for preprints. Posting there does not involve journal peer review.
