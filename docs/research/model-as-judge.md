---
title: "When can you trust a model that grades another model?"
date: 2026-12-30
---

# When can you trust a model that grades another model?

Evaluating the evaluator is the part of working with language models that interests me most. Getting one model to mark another's answers is quick and cheap, so of course people do it. But who marks the marker? Model judges have real biases, according to the studies I read, so a judge needs checking on the very task it will do. How big each bias is today is harder to say, since the numbers belong to particular models and prompts.

## It can agree with people about as often as people do

[Zheng and colleagues (2023)](https://arxiv.org/abs/2306.05685) have the encouraging result. On first-turn questions in their benchmark, MT-Bench, the GPT-4 judge agreed with human raters 85% of the time. Humans agreed with each other 81% of the time.[^1] Those figures leave out ties and verdicts that changed when the two answers swapped places; count them and you get 66% and 63%. So the judge was about as consistent with people as people were with one another. That is not the same as being right.

[Thakur and colleagues (2025)](https://aclanthology.org/2025.gem-1.33/) picked an easier job: mark short factual answers correct or incorrect against a reference. Three human judges agreed almost perfectly. Only three large models came close,[^2] and even they fell short of the humans. Raw percentage agreement turned out to hide things, too. Some judges agreed more than 90% of the time and still gave scores more than 10 points away from the human ones. A chance-corrected measure did better at telling judges apart.[^3]

## Which answer came first? How long was it? Who wrote it?

A judge can care about all three.

[Wang and colleagues (2024)](https://aclanthology.org/2024.acl-long.511/) simply swapped the two answers and asked again. When GPT-4 compared Vicuna-13B with ChatGPT, its verdict conflicted in 46.3% of 80 cases. When it compared Vicuna-13B with a weaker model, the figure was 5.0%. Order seems to matter most when the answers are close, which is often exactly the comparison you care about.

Longer answers can get rewarded for being longer. [Dubois and colleagues (2024)](https://arxiv.org/abs/2404.04475) took one model on the AlpacaEval benchmark, asked it to be concise or to be detailed, and watched its win rate move from 22.9% to 64.3%. A statistical correction for length shrank that range to between 41.9% and 51.6%, and brought the model rankings closer to those from human votes.[^4]

Then there is vanity. [Panickssery, Bowman and Feng (2024)](https://arxiv.org/abs/2404.13076) found that model judges favoured summaries they had written themselves, and fine-tuning a model to recognise its own writing better strengthened the preference.[^6] Zheng and colleagues saw signs of the same thing but could not settle it with their data.

## Could it replace a human annotator?

[Calderon, Reichart and Dror (2025)](https://aclanthology.org/2025.acl-long.782/) ask something sharper than "is agreement high?". Take a modest sample labelled by at least three people. Remove one person at a time, and ask whether the model matches the remaining people at least as well as the removed person does, allowing for the model being cheaper.[^7] They call this the alternative annotator test.

The results were mixed. On nine of ten datasets, at least one model passed with at least one prompting method, so replacement can be justified. But on their MT-Bench data, with three expert raters, no model passed in the basic setting, where accuracy against the majority view ranged from 52% to 68%.[^8] That does not overturn Zheng's result, since the judges, sample and pass mark all differ. It does mean that "agrees about as well as people do" depends a lot on how you compare.

## How I would check one

The studies don't prescribe a routine, so this one is mine. I would treat a model judge like any measuring instrument and calibrate it for the job in front of it.

- Start with people: write the marking guide, then have at least three of them label a random sample from the real task.
- If they can't agree with each other, the question needs fixing before anything gets automated.
- Compare the judge with them using a chance-corrected measure. Then actually read the disagreements.
- Run each pair in both orders. When the verdict flips, call it a tie or send it to a person.
- Pad an answer and see whether its mark goes up.
- Where possible, pick a judge unrelated to the models being compared.
- Look at important subgroups as well as the average.
- New judge model, new prompt or new material means checking again.

How far to trust it depends on what a wrong verdict costs. For screening piles of drafts during development, a judge with known and stable leanings may be fine. For a release decision, or a claim you make to others, I would keep people in the loop.

## What I still don't know

These studies cover chat answers, summaries, factual questions and annotation tasks. They cannot tell you how a given judge will behave on new material, and model versions change faster than papers appear. Human labels are a wobbly yardstick as well: raters disagree, and they may share some of the same leanings, such as a liking for detail. So I would love to follow one judge across several model updates, and set its verdicts against outcomes that don't depend on anyone's opinion.

## References

Calderon, N., Reichart, R., & Dror, R. (2025). The alternative annotator test for LLM-as-a-judge: How to statistically justify replacing human annotators with LLMs. *Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics*, 16051–16081. https://doi.org/10.18653/v1/2025.acl-long.782

Dubois, Y., Galambosi, B., Liang, P., & Hashimoto, T. B. (2024). Length-controlled AlpacaEval: A simple way to debias automatic evaluators. arXiv. https://arxiv.org/abs/2404.04475

Panickssery, A., Bowman, S. R., & Feng, S. (2024). LLM evaluators recognize and favor their own generations. *Advances in Neural Information Processing Systems*, *37*, 68772–68802. https://doi.org/10.52202/079017-2197

Thakur, A. S., Choudhary, K., Ramayapally, V. S., Vaidyanathan, S., & Hupkes, D. (2025). Judging the judges: Evaluating alignment and vulnerabilities in LLMs-as-judges. *Proceedings of the Fourth Workshop on Generation, Evaluation and Metrics (GEM²)*, 404–430. https://aclanthology.org/2025.gem-1.33/

Wang, P., Li, L., Chen, L., Cai, Z., Zhu, D., Lin, B., Cao, Y., Kong, L., Liu, Q., Liu, T., & Sui, Z. (2024). Large language models are not fair evaluators. *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics*, 9440–9450. https://doi.org/10.18653/v1/2024.acl-long.511

Zheng, L., Chiang, W.-L., Sheng, Y., Zhuang, S., Wu, Z., Zhuang, Y., Lin, Z., Li, Z., Li, D., Xing, E. P., Zhang, H., Gonzalez, J. E., & Stoica, I. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. *Advances in Neural Information Processing Systems*, *36*, 46595–46623. https://doi.org/10.52202/075280-2020

[^1]: Zheng and colleagues, section 4.2 and Table 5. The human raters numbered 58, mostly graduate students. Chance agreement is 50% without ties and 33% with them.

[^2]: GPT-4 Turbo, Llama-3 70B and Llama-3.1 70B. This is a paper from a workshop (GEM²) rather than a main conference.

[^3]: A chance-corrected measure discounts the agreement two raters would reach by luck. The study uses Scott's pi. Its task was deliberately simple, using the TriviaQA question set.

[^4]: The win rates are for one GPT-4 model measured against itself as the baseline. The human comparison is with Chatbot Arena rankings, where rank correlation rose from 0.94 to 0.98; the authors treat those rankings as a "silver standard", not ground truth (sections 2 and 4).


[^6]: The experiments used news summarisation with GPT-4, GPT-3.5 and Llama 2. The authors note that the link between self-recognition and self-preference does not by itself prove cause (section 3).

[^7]: The allowance is a margin set by the researcher, larger when the human raters are more expensive. The procedure also adjusts for running several statistical tests at once (section 3).

[^8]: Calderon and colleagues, Table 2. Other prompting methods were tried on random subsets (Table 3), and on average none reached the pass mark on MT-Bench there either.
