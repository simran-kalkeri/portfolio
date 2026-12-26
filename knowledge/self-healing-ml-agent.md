---
id: self-healing-ml-agent
title: Self-Healing ML Agent
visibility: public
repository: https://github.com/simran-kalkeri/self-healing-pipeline-agent
status: complete
---

# Self-Healing ML Agent

## Summary
The Self-Healing ML Agent detects, diagnoses and repairs data and model failures in a machine learning pipeline that uses images, text and tabular data, and measures how well it does that on planted faults. In a 264-run benchmark it located all 21 planted faults in every seed, including eight it had never been built for. Repair is harder: its rule-based version won back 17% of the lost score on known faults and 26% on unseen ones. It rolls back repairs that do not help and hands over to a person when it is stuck. Version 1.0.0 is complete, with an app, a service and a project website.

## Why Simran built it
Simran built the Self-Healing ML Agent to explore whether an agent can take over a manual loop in machine learning work: finding out why a model that trained fine started doing badly because its data broke, fixing it without leaking the test set, and knowing when to stop. She wanted the project to show both a working agent loop and a fair measurement of it.

## The problem
The Self-Healing ML Agent targets failures that raise no error: label noise, leaked validation rows, a missing group of examples, or a shortcut the model learns to cheat with. Finding which of these happened, fixing it without leaking the test set, and knowing when to stop is manual work. The project asks whether an agent can do that loop on its own.

## How it works
The Self-Healing ML Agent runs a LangGraph loop:
1. Check the data against a written contract.
2. Run eight diagnostic tools: schema, missing inputs, class balance, label issues, image quality, leakage, drift and shortcuts.
3. Train the model and score it on validation data.
4. Choose one of 12 typed repairs, using fixed rules, an LLM, or at random as a baseline.
5. Apply the repair to a new version of the data. If it does not help, roll it back exactly.
6. Stop when the pipeline is healthy, nothing is left to try, or a budget runs out. The locked test split is scored once, at the end.

For faults it has no tool for, it compares the data and model with a profile of the clean pipeline. It can then investigate with an LLM, write a repair that runs in a sandbox, save it as a reusable skill, or escalate to a person with an incident report.

It also works on your own data. You upload a table, with images and training code if you have them. It proposes how to read the table and asks before it changes anything. You get back the repaired data, a cell-by-cell list of changes, a report and the model.

## Architecture
The Self-Healing ML Agent is a Python package, `shagent`, with separate parts for data and locked splits, cached embeddings, models, fault injectors, diagnostics, repairs, the LangGraph agent and the fault-agnostic layer. The model joins image and text embeddings from open_clip ViT-B-32 with tabular features in a small neural network; LightGBM is the second model.

Around it there is a FastAPI service with a database queue and a worker, and a Streamlit app that replays eight recorded runs, including ones that fail. Uploaded code and generated repairs run in a new Docker container per call, with no network and a read-only root. An earlier tabular version, v3, is kept in `legacy/v3`.

## Key design decisions
- The Self-Healing ML Agent locks the test split by hashing its ids. Faults and repairs never touch it, and it is scored once per run.
- Repairs never change the version they start from, so a rollback is exact.
- At most 20% of the training rows can be dropped and no class can be removed, so the agent cannot improve its score by deleting hard examples.
- Near-duplicate products are grouped before splitting, and category words are removed from product titles, so the model cannot get easy answers.
- The LLM reads only a compact diagnostic report, never the raw data, and a rule-based agent is the baseline it has to beat.

## Results and evaluation
The Self-Healing ML Agent is measured on 37,390 fashion products in 30 classes, with images, titles and attributes. The clean model reaches 0.953 test macro-F1. The benchmark is 22 scenarios, 4 policies and 3 seeds: 264 runs.

- Detection: all 13 known fault scenarios were caught by the right tool, and all 8 held-out faults were located in all 3 seeds. No fault tool fired on clean data.
- Repair is modest and is the agent's weak side: the rules won back only 17% of the lost score on known faults and 26% on unseen faults. Random repairs won back 19% and 8%. A pipeline crashed by a renamed column was restored in all 3 seeds.
- Safety: with the rules, 2 of 66 runs ended worse than not repairing, and clean data was never changed.
- No policy clearly beat another on test score. The LLM tied with the rules, so what the agent buys here is safety more than score.
- A model check that raised false alarms on 6 of 9 healthy retrained models was fixed, and now raises 0 of 9. The published benchmark was run before that fix.

## Tests on real data
The Self-Healing ML Agent was also tried on two datasets it was not built on. On 97,094 rows of network traffic it read the columns correctly and rightly made no repair. On 900 book covers with 24% of the training labels changed, it won back none of the lost score: it noticed the problem but could not tell which labels were wrong. It rolled back the repairs that hurt.

## Tech stack
- The Self-Healing ML Agent uses Python 3.11+, PyTorch, LightGBM, scikit-learn and open_clip ViT-B-32.
- LangGraph runs the agent loop and Pydantic types its decisions. The LLM is optional: Groq or a self-hosted model.
- FastAPI, SQLAlchemy, Postgres and Docker Compose run the service. Streamlit is the app.
- pandas and pyarrow store the data. pytest, ruff and GitHub Actions check the code.

## Challenges
The hardest part of building the Self-Healing ML Agent was keeping structural fixes from looking like failures, because casting a column fixes the error in one loop while the score only rises in the next. It now judges every repair in the next loop, against the version it was applied to, and judges some repairs by whether the fault is gone and not by the score.

- Removing watermarked photos lost useful images, so the agent rolled that repair back. Painting the watermark out instead kept the photos and won back part of the loss.
- Knowing where a fault is did not always tell the agent what to do about it. Finding faults is its strong part, and mending them is the harder half.

## Next steps
Next for the Self-Healing ML Agent: rerun the full benchmark with the latest fixes, try a larger LLM and more seeds, and improve recovery from wrong labels.

## Links
- Website: https://simran-kalkeri.github.io/self-healing-pipeline-agent/
- Repository: https://github.com/simran-kalkeri/self-healing-pipeline-agent
- Dataset: https://huggingface.co/datasets/ashraq/fashion-product-images-small

## Frequently asked questions
**Is the Self-Healing ML Agent finished?**
Yes. Version 1.0.0 is complete: the agent, the 264-run benchmark, uploads for your own data, the service, the Streamlit app and a project website.

**How good is the Self-Healing ML Agent at finding and repairing faults?**
It is very good at finding faults: it located all 21 planted faults in all 3 seeds, including eight it had never been built for. It is only modest at repairing them: the rules won back 17% of the lost score on known faults and 26% on unseen ones.

**Does the LLM do better than the rules?**
No. In the benchmark the LLM, the rules and random repairs could not be separated on test score. The rules were the safest: they never changed clean data and ended worse in the fewest runs. The LLM tested was a small self-hosted one, gpt-oss:20b, so a larger one may do better.

**What does the Self-Healing ML Agent do when it cannot fix something?**
It rolls back repairs that did not help, stops, and writes an incident report for a person: what changed, where, the evidence and what it tried.

**Can I use the Self-Healing ML Agent on my own data?**
Yes. You upload a table, with images if you have them, and it asks before it changes anything. It handles classification only.

**What dataset does the Self-Healing ML Agent use?**
Fashion Product Images (Small): 37,390 products with an image, a title and attributes, sorted into 30 product types.

**Why is the test set locked?**
The agent evaluates itself on validation data many times, so the test set is kept clean and scored once per run to give an honest number.

**What was version 3 of the Self-Healing ML Agent?**
An earlier, tabular-only version. It put a failure into a synthetic dataset, and a LangGraph loop asked a Groq LLM for a fix until F1 reached 0.80 or another stop condition was met.
