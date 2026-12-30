---
title: "Who should get the credit when the result is shared?"
date: 2026-12-30
---

# Who should get the credit when the result is shared?

One payment, several contributors, and a column that has to add up to the total. That is the whole problem of attribution, and it looks like arithmetic until you try it. Attribution is something I work on, and what keeps it interesting is that the sum can be perfectly correct while the split is still a matter of argument.

A museum pass makes a small, clean test case. A visitor pays once and may then enter several museums. At the end of the season somebody has to cut up the money. You know exactly who paid what and who walked through which door. Surely that settles it?

## Five passes, three museums

[Martínez and Sánchez-Soriano (2023)](https://arxiv.org/abs/2307.00622) give a toy case.[^1] Three museums, five passes, each costing 1. One holder visits only the first museum. One visits the first and second. Two visit only the second. The fifth goes nowhere at all. Nobody visits the third.

**By visit count.** There are five visits: two to the first museum and three to the second. Share the 5 in proportion and you get 2, 3 and 0.

**By pass.** [Ginsburgh and Zang (2003)](https://doi.org/10.1016/S0899-8256(03)00013-7) propose splitting each holder's payment equally among the museums that holder visited. They show that this is the Shapley value of the game, a classic recipe from cooperative game theory for dividing what a group earns together.[^2] The four used passes come out as 1.5, 2.5 and 0.

Already the two disagree, although both sound like "paying for use". In the first, a keen visitor who goes everywhere moves more money. In the second, every pass counts once, however busy its owner was.

And the fifth pass? The per-pass rule has nothing to say about it, because there is nobody to divide it between. It could go equally to all three museums, or only to the two that had visitors, or in proportion to visits. Each choice is easy to code, and each pays somebody differently.

## Should zero visits mean zero money?

The Shapley answer is yes. A museum that no holder visited gets nothing, a condition known as the dummy axiom. It is hard to object to until you picture a small local museum that the city wants to keep alive.

Martínez and Sánchez-Soriano relax the condition. Start with the simpler world where every pass holder visits at least one museum. An unvisited museum may receive something, as long as it gets no more than any visited one. Among rules that treat identical museums identically and give the same answer whether you settle twice a year or once, this opens up a family of mixtures: part equal split, part per-pass split.[^3]

You can also cap the generosity, saying that an unvisited museum gets at most a fraction τ (between 0 and 1) of what any visited museum gets. With two further conditions in the paper, the permitted share of the equal split depends on τ *and* on the number of pass holders.[^4] A cap that sounds generous, say half, can leave a very thin slice of equal sharing once there are many holders, because the promise has to hold even for the most lopsided pattern of visits.

Now let the fifth holder back in, the one who goes nowhere, and something breaks. Ask that any cap below 1 holds, and also that an unvisited museum's share does not depend on how the visits are spread among the others, and **no rule at all** can do both.[^5] Not an awkward rule or an unpopular one. None.

That is the best lesson in the paper for me. An attribution rule is a bundle of promises. Promises that each sound mild can squeeze each other hard, or turn out to be incompatible once the data includes the case everyone preferred to leave out.

## What the split does not tell you

Ginsburgh and Zang raise a sharp point themselves: people may buy mainly because of one provider and then use others too, so raw usage can misstate a museum's real power. They offer the Shapley value as the measure of that power. Here I part ways a little, on my own account. Visit records show what each holder used, and still not why they bought. Perhaps one famous museum is the reason all five people paid, and the others are a pleasant extra. Or perhaps the holder would have visited the small museum anyway and paid at the door, in which case the pass has moved money around without creating any. Entry records after purchase cannot separate these stories.

That is the line I would draw in any attribution work, whether the contributors are museums, series on a streaming service (the authors' own comparison) or steps on the way to a purchase. **Allocation** answers "how shall we divide what happened?" **Incrementality** answers "what would have happened without this one?" The first is a rule you choose and defend. The second is an estimate you have to earn, usually by comparing against a world where the contributor was absent.

It is tempting to slide from one to the other. A dashboard says a channel "drove" 30% of revenue, and by the next meeting someone proposes that removing it would lose 30%. Nothing in the allocation says so.

## Running the rules side by side

Take visit records from a pass scheme and run the rules side by side. Which museums change rank? Does the answer depend mostly on the rule, or on the handful of holders who visit nothing? I would report that spread next to any single figure.

Then I would look for a natural comparison: a museum joining or leaving the scheme, or a price change. If pass sales barely move when a museum with a large allocated share drops out, the share was describing traffic, not pull. Such events are rarely clean, since a museum may leave for reasons that also affect demand, so I would treat the result as a clue.

## References

I read the Ginsburgh and Zang working paper and the Martínez and Sánchez-Soriano preprint; for Shapley (1953) I relied on the bibliographic record.

Ginsburgh, V., & Zang, I. (2003). The museum pass game and its value. *Games and Economic Behavior*, *43*(2), 322–325. https://doi.org/10.1016/S0899-8256(03)00013-7

Martínez, R., & Sánchez-Soriano, J. (2023). Order preservation with dummies in the museum pass problem. arXiv. https://arxiv.org/abs/2307.00622 (journal version: *Annals of Operations Research*, *356*, 11–29, https://doi.org/10.1007/s10479-023-05654-2)

Shapley, L. S. (1953). A value for n-person games. In H. W. Kuhn & A. W. Tucker (Eds.), *Contributions to the theory of games* (Vol. II, pp. 307–318). Princeton University Press. https://doi.org/10.1515/9781400881970-018

[^1]: Example 1 in the 2023 preprint, which is the version I read. The figures for the four used passes are my arithmetic on their example.

[^2]: The Shapley value (Shapley, 1953) averages each player's added contribution over every order in which the players could join. I read the May 2002 working paper version of Ginsburgh and Zang.

[^3]: Theorem 2. The mixing weight may differ from one pass holder to another, depending on which museums that person visited.

[^4]: Theorem 4, on the smaller domain where every holder visits somewhere. It adds that holders' names don't matter and that an unvisited museum's share ignores how visits are spread among the others. The weight on the equal split can be at most τ / (n + τ(1 − n)), where n is the number of holders. With τ = 0.5 and 1,000 holders that is about 0.001 (my arithmetic).

[^5]: Proposition 1 of the preprint. Without the cap there are still workable rules: split each used pass among the museums visited, an unused one among all, and mix that with an equal split (Theorem 5).
