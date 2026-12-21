---
id: self-healing-ml-agent
title: Self-Healing ML Agent
visibility: public
repository: https://github.com/simran-kalkeri/self-healing-pipeline-agent
status: in-progress
---

# Self-Healing ML Agent

## Summary
The Self-Healing ML Agent detects, diagnoses and repairs data and model failures in a machine learning pipeline that uses images, text and tabular data, and measures how well it does that on a benchmark of planted faults. Its diagnostic tools catch all 13 test fault scenarios with no false alarms on clean data, and its rule-based agent wins back 46% of the lost macro-F1 on average across the six faults that hurt the model. Version 4 is in progress: weeks 1 to 4 of an 8-week plan are done. An earlier tabular version (v3) is complete.

## Why Simran built it
Simran built the Self-Healing ML Agent to explore whether an agent can take over a manual loop in machine learning work: finding out why a model that trained fine started doing badly because its data broke, fixing it without leaking the test set, and knowing when to stop. She wanted the project to show both a working agent loop and a fair measurement of it.

## The problem
The Self-Healing ML Agent targets failures that raise no error: label noise, leaked validation rows, a missing group of examples, or a shortcut the model learns to cheat with. Finding which of these happened, fixing it without leaking the test set, and knowing when to stop is manual work. The project asks whether an agent can do that loop on its own.

## How it works
The Self-Healing ML Agent v4 runs a LangGraph loop:
1. Check the data against a written contract.
2. Run eight diagnostic tools: schema, missing inputs, class balance, label issues, image quality, leakage, drift and shortcuts.
3. Train the model and score it on validation data.
4. Choose one of 12 typed repairs, using fixed rules, an LLM, or at random as a baseline.
5. Apply the repair to a new version of the data. If it does not help, roll it back exactly.
6. Stop when the pipeline is healthy, nothing is left to try, or a budget runs out. The locked test split is scored once, at the end.

For faults it has no tool for, it compares the data and model with a profile of the clean pipeline. It can then investigate with an LLM, write a repair that runs in a restricted sandbox, save it as a reusable skill, or escalate to a person with an incident report.

## Architecture
The Self-Healing ML Agent v4 is a Python package, `shagent`, with separate parts for data and locked splits, cached embeddings, models, fault injectors, diagnostics, repairs, the LangGraph agent and the fault-agnostic layer. The model joins image and text embeddings from open_clip ViT-B-32 with tabular features in a small neural network; LightGBM is the second model. Every run writes a trace and a report. Version 3, a tabular LangGraph and Groq loop, is kept in `legacy/v3`.

## Key design decisions
- The Self-Healing ML Agent locks the test split by hashing its ids. Faults and repairs never touch it, and it is scored once per run.
- Repairs never change the version they start from, so a rollback is exact.
- At most 20% of the training rows can be dropped and no class can be removed, so the agent cannot improve its score by deleting hard examples.
- Near-duplicate products are grouped before splitting, and category words are removed from product titles, so the model cannot get easy answers.
- The LLM reads only a compact diagnostic report, never the raw data, and a rule-based agent is the baseline it has to beat.

## Results and evaluation
The Self-Healing ML Agent v4 is measured on 37,390 fashion products in 30 classes, with images, titles and attributes. The clean model reaches 0.953 test macro-F1.

- Detection: the right tool caught all 13 planted fault scenarios, and no tool fired on clean data.
- Repair: the rule-based agent won back 46% of the lost macro-F1 on average over the six faults that hurt the model, and restored a pipeline that a renamed column had crashed. The best cases were class imbalance (78%), watermarked images (74%) and leaked codes (72%). Label noise was the hardest, at 12%.
- Unknown faults: all five development faults were noticed and located, and without an LLM the agent escalated them.

The LLM policy and its generated repairs are built and tested with a scripted model. Their run on real data is part of week 5.

## Tech stack
- The Self-Healing ML Agent v4 uses Python 3.11+, PyTorch, LightGBM, scikit-learn and open_clip ViT-B-32.
- LangGraph runs the agent loop, Pydantic types its decisions, and Groq (`llama-3.3-70b-versatile`) powers the LLM policy.
- pandas and pyarrow store the data. pytest, ruff and GitHub Actions check the code.
- Version 3 uses LangGraph, Groq, scikit-learn, imbalanced-learn and Streamlit.

## Challenges
The hardest part of building the Self-Healing ML Agent was keeping structural fixes from looking like failures, because casting a column fixes the error in one loop while F1 only rises in the next. Version 4 judges every repair in the next loop, against the version it was applied to, and judges some repairs by whether the fault is gone and not by the score.

- Removing watermarked photos lost useful images, so the agent rolled that repair back. Painting the watermark out instead kept the photos and won back 74% of the loss.

## Next steps
Week 5 of the Self-Healing ML Agent is the full benchmark: eight held-out unknown faults, and rules against the LLM against random choices. Uploads and a production service follow.

## Links
- Repository: https://github.com/simran-kalkeri/self-healing-pipeline-agent
- v3 version: tag `v3-tabular`, folder `legacy/v3`
- Dataset: https://huggingface.co/datasets/ashraq/fashion-product-images-small

## Frequently asked questions
**Is the Self-Healing ML Agent finished?**
No. Version 3 (tabular) is complete. Version 4 is in progress, with weeks 1 to 4 of 8 done.

**What does the Self-Healing ML Agent v3 do?**
It injects a failure into a synthetic tabular dataset, then a LangGraph loop detects the problem, trains a model, asks a Groq LLM for a fix, applies it, scores the action, and stops when F1 reaches 0.80 or another stop condition is met.

**What dataset does v4 use?**
Fashion Product Images (Small): 37,390 products with an image, a title and attributes, sorted into 30 product types.

**What are the current v4 results?**
All 13 planted fault scenarios are detected with no false alarms on clean data, and the rule-based agent wins back 46% of the lost macro-F1 on average across the six damaging faults.

**Why is the test set locked?**
The agent evaluates itself on validation data many times, so the test set is kept clean and scored once per run to give an honest number.

**Which LLM does it use?**
Groq with `llama-3.3-70b-versatile`. The v4 LLM policy is built, and its real-data comparison with the rules comes in week 5.
