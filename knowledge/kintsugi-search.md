---
id: kintsugi-search
title: Kintsugi Search Engine
visibility: public
repository: https://github.com/simran-kalkeri/search-engine
status: complete
---

# Kintsugi Search Engine

## Summary
The Kintsugi Search Engine is a shop search, written in Python and Flask, that mends misspelled queries. It compares each word it does not know with the words the shop really uses, repairs it, shows the shopper what changed, and then ranks the products. It began during Simran's 2025 internship at KnitSpace and was rebuilt in December 2026 as one engine with tests, a benchmark and a project site. In the benchmark, it put a right product first for 199 of 200 deliberately broken searches.

## Why Simran built it
Simran started the Kintsugi Search Engine during her 2025 internship at KnitSpace, working on the fact that real shoppers type badly and product data is messy. She wanted imperfect queries to be repaired into useful ranked results instead of being thrown away.

## The problem
The Kintsugi Search Engine deals with the fact that real shoppers type badly. Type "blak bootz" and a strict keyword search comes back empty. The engine repairs the query to "black boots", says so, and finds the products.

## How it works
The Kintsugi Search Engine handles a query in these steps:
1. Read the filters, such as `brand:norvik`, `color:"navy"`, `price<5000`, `rating>=4.5`, `under 900` or `between 1k and 2,500`.
2. Repair the remaining words. Every word the shop does not know is compared with the words it does, using an edit distance where the slips people really make are cheap: a doubled letter, two letters swapped, the key next door, one vowel for another, or spelling by ear ("headfones"). Words typed apart are joined and words run together are split.
3. Rank the products with BM25 over weighted fields, so a word in the name counts for more than one in the features.
4. Raise products that people opened for the same query, by at most half.
5. Return the products together with each repair. One click searches for exactly what was typed.

## Architecture
The Kintsugi Search Engine is a small Python package. `repair.py` mends queries, `engine.py` handles ranking, suggestions and similar products, `filters.py` reads filters such as `price<5000`, `clicks.py` keeps clicks in SQLite, and `web.py` serves the web page and a JSON API. Products can be JSON or CSV. The project site runs a JavaScript copy of the engine, and a test checks that both copies give the same answers to more than 350 queries.

## Key design decisions
- The Kintsugi Search Engine learns its words from the shop's own products, so there is no list of typos to maintain.
- Every repair is shown to the shopper, letter by letter, instead of being made silently.
- Everyday things the shop does not sell, such as "sofa", are left alone and named as not sold here.
- Click learning follows Pólya's urn: each query starts with five plain balls and every click adds one. A visitor counts once per query and product.
- Flask is the only dependency needed to run it.

## Results and evaluation
The Kintsugi Search Engine's benchmark breaks 200 searches with a random typing mistake in every longer word. A right product came first in 199 of 200, compared with 3 of 200 when the repair was turned off. None of the 200 correctly typed searches was changed. Of 50 misspellings written by hand after the engine was finished, 44 were mended exactly as meant. For things the shop does not sell, 38 of 40 were left alone. A broken search takes about 30 ms on a laptop. The numbers come from a made-up shop of 450 products.

## Tech stack
- The Kintsugi Search Engine is written in Python with Flask.
- SQLite stores clicks.
- pytest, ruff and GitHub Actions check it.
- The project site uses JavaScript.

## Challenges
The hardest part of building the Kintsugi Search Engine was balancing aggressive query repair against changing words that were already correct. Every repair is shown to the shopper, and in the benchmark none of the 200 correctly typed searches was changed.

## Next steps
The Kintsugi Search Engine was measured on a made-up shop, so the natural next step is trying it on a real product catalogue with real shoppers.

## Links
- Repository: https://github.com/simran-kalkeri/search-engine
- Project site: https://simran-kalkeri.github.io/search-engine/

## Frequently asked questions
**What is the Kintsugi Search Engine?**
A shop search in Python and Flask that repairs misspelled queries, shows the repair and ranks the products. It began during Simran's 2025 internship at KnitSpace and was rebuilt in December 2026.

**Why is it called Kintsugi?**
Kintsugi is the Japanese craft of joining broken pottery with gold instead of hiding the cracks. The engine repairs broken queries and shows where it mended them.

**How does it handle typos?**
It compares each unknown word with the words the shop uses, with an edit distance where common slips are cheap, and picks the closest word. Ties go to the word that is used more and that appears with the rest of the query.

**How accurate is it?**
A right product came first for 199 of 200 searches broken with random typing mistakes, on a made-up shop of 450 products.

**How fast is it?**
About 30 ms for a broken search on a laptop, and about 80 ms in a trial with 21,000 made-up products.

**What changed from the first version?**
The internship version blended TF-IDF, sentence embeddings, a product graph and click models. A companion tool, Mini Parser, filtered products with structured queries. The rebuilt version is one smaller engine that includes the filters, and is built around query repair and BM25 ranking, with tests and a benchmark.

**Can I try it?**
Yes. The project site at https://simran-kalkeri.github.io/search-engine/ runs the engine in the browser.
