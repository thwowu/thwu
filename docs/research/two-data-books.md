---
title: "Two data books"
date: 2026-12-30
---

# Two data books

Two books for people who spend their days moving data about. One gets you out of trouble at the keyboard, the other in the meeting room.

## SQL Cookbook, Anthony Molinaro and Robert de Graaf

The title is not being coy. You arrive with a problem, find the recipe and adapt it to whatever database is in front of you. Running totals, ranking, gaps in a sequence, pivoting rows into columns: all the things that sound easy until Friday afternoon.

It handles several database systems side by side, which is its quiet strength. The same question gets a slightly different answer in each, and seeing them together shows which parts are SQL and which are local custom. The second edition leans heavily on window functions, so plenty of jobs that once needed a self-join and some patience become a few readable lines.

Please don't read it as a course. It is a thing to look things up in, and it pays off once you know the basics. Some recipes build on earlier ones, so dropping into the middle can mean paging back. As with any cookbook, results may vary with the ingredients, especially the NULLs.

NULL deserves the warning. It is not zero and not an empty string but "unknown". Compare it with anything, even another NULL, and you don't get "true". Rows then slip quietly out of a result that looks perfectly fine.

## Deciphering Data Architectures, James Serra

Warehouse, fabric, lakehouse, mesh: four words that can fill an entire planning meeting while everybody means something different. Serra takes the modern versions one at a time and, most usefully, says what each one makes you give up.

Very roughly, the warehouse offers order and asks for work up front. The lakehouse keeps the cheap, flexible storage of a data lake and tries to add back the guarantees people missed. The fabric adds layers for finding, governing and connecting data across places. The mesh is as much about people as technology: the teams closest to the data own it and publish it as a product, which only works if those teams have the time and the appetite.

You can't buy any of them in a box, and real platforms borrow from several. The book stays high-level. That suits a team that needs to agree what its words mean before a design discussion. If you have been doing architecture for years, you may want more depth.

It is also a useful reminder that naming an architecture and building it are two separate milestones. The first can be done before lunch.

## Sources

- Anthony Molinaro and Robert de Graaf, *SQL Cookbook*, 2nd edition, O'Reilly, 2020. [Publisher's page](https://www.oreilly.com/library/view/sql-cookbook-2nd/9781492077435/).
- James Serra, *Deciphering Data Architectures*, O'Reilly, 2024. [Publisher's page](https://www.oreilly.com/library/view/deciphering-data-architectures/9781098150754/).
