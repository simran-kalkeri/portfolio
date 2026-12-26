---
id: dc-sam
title: DC-SAM (Domain-Consistent SAM)
visibility: public
repository: https://github.com/simran-kalkeri/domain-bed
status: complete
---

# DC-SAM (Domain-Consistent SAM)

## Summary
DC-SAM is a domain generalisation algorithm added to a fork of DomainBed, the PyTorch benchmark suite from Facebook Research. It takes the CORAL objective (cross-entropy plus feature alignment between domains) and trains it with Sharpness-Aware Minimization (SAM). The project compares ERM, SAM, CORAL and DC-SAM over 96 runs on PACS and VLCS. Plain SAM had the best average on both datasets and DC-SAM came second, ahead of ERM and CORAL. It was a team project.

## Why Simran built it
DC-SAM was built by Simran's team as a project on domain generalisation. The team wanted to find out whether combining sharpness-aware training with feature alignment across domains improves accuracy on unseen domains, in a same-backbone comparison on the DomainBed benchmark.

## The problem
DC-SAM targets domain shift. A model trained on photos, cartoons and paintings often fails on sketches, because it learns features tied to the training domains. Two known ideas help in different ways: SAM looks for flat minima, which tend to generalise better, and CORAL pulls the feature statistics of the training domains together. The project asks whether the two are better together than apart.

## How it works
DC-SAM runs this training step:
1. Take one minibatch from each training domain (32 images per domain).
2. Compute cross-entropy, averaged over the domains.
3. Compute the CORAL penalty: how far apart the feature means and covariances of each pair of domains are.
4. Total loss = cross-entropy + `mmd_gamma` × CORAL penalty.
5. SAM first step: move the weights a distance `rho` (0.05) uphill along the normalised gradient.
6. SAM second step: recompute the same loss there, restore the original weights, and update with Adam.
With the CORAL weight at 0 it is exactly plain SAM, and with `rho` at 0 it is exactly plain CORAL. Tests check both. There is no extra re-weighting of domains.

## Architecture
DC-SAM lives inside the DomainBed codebase as one more algorithm, next to a plain SAM baseline and the existing ERM and CORAL. The SAM two-step update is shared code. The comparison script trains all four methods on the same data splits, and everything else (datasets, networks, training script, model selection) is standard DomainBed. The project site at https://simran-kalkeri.github.io/domain-bed/ shows the results.

## Key design decisions
- A 2×2 comparison: ERM (neither idea), SAM only, CORAL only, and DC-SAM (both), so the effect of each part can be seen.
- Three seeds for every combination of dataset, method and held-out domain, so the spread between runs is visible.
- The same ResNet-18 backbone, learning rate (5e-5, Adam), batch size and 5,000 steps for all methods.

## Results and evaluation
DC-SAM was measured over 96 runs: 2 datasets × 4 methods × 4 held-out domains × 3 seeds, with ResNet-18 and 5,000 steps (accuracy on the held-out domain, %).

PACS average: ERM 80.0 ± 1.7, SAM 82.0 ± 0.6, CORAL 80.1 ± 0.6, DC-SAM 81.2 ± 0.5. VLCS average: ERM 74.7 ± 0.6, SAM 76.2 ± 0.8, CORAL 73.8 ± 0.1, DC-SAM 75.5 ± 0.7.

Plain SAM has the best average on both datasets. DC-SAM is second: 1.2 points above ERM on PACS and 0.8 on VLCS, and above CORAL on both. The gap between SAM and DC-SAM is about the size of the spread between seeds.

DC-SAM was the best method on two held-out domains: PACS Sketch (79.3, against 70.1 for ERM and 77.7 for SAM) and VLCS SUN09 (71.1). Its cost is about 1.7 times the training time per step, because SAM needs two passes.

## Tech stack
- DC-SAM uses Python and PyTorch for the algorithm and training.
- DomainBed (Facebook Research): benchmark datasets, training loop, hyperparameter registry, result collection.
- torchvision ResNet-18 (ImageNet-pretrained): backbone.
- PACS and VLCS: domain generalisation benchmark datasets.
- Hugging Face: source for the PACS download script.

## Challenges
The hardest part of building DC-SAM was getting training to converge at a practical speed. An early version used SGD with a learning rate of 5e-5 and trained far too slowly; the current version uses Adam.

## Next steps
DC-SAM is evaluated on PACS and VLCS with ResNet-18 at 5,000 steps. Natural next steps are larger DomainBed benchmarks such as OfficeHome, TerraIncognita and DomainNet, and comparisons with more published DomainBed methods.

## Links
- Repository: https://github.com/simran-kalkeri/domain-bed
- Project site: https://simran-kalkeri.github.io/domain-bed/
- Upstream DomainBed: https://github.com/facebookresearch/DomainBed
- DomainBed paper, "In Search of Lost Domain Generalization": https://arxiv.org/abs/2007.01434

## Frequently asked questions
**What is DC-SAM?**
A domain generalisation algorithm that trains the CORAL objective with Sharpness-Aware Minimization, implemented in a fork of DomainBed.

**How does DC-SAM differ from plain SAM?**
It adds the CORAL penalty, which aligns feature statistics across domains, and applies SAM to the combined loss. With the CORAL weight at 0 it is plain SAM.

**What results did DC-SAM get?**
Over 96 runs with three seeds each, plain SAM came first and DC-SAM second, ahead of ERM and CORAL. PACS average: ERM 80.0 ± 1.7, SAM 82.0 ± 0.6, CORAL 80.1 ± 0.6, DC-SAM 81.2 ± 0.5. VLCS average: ERM 74.7 ± 0.6, SAM 76.2 ± 0.8, CORAL 73.8 ± 0.1, DC-SAM 75.5 ± 0.7. DC-SAM was best on PACS Sketch and VLCS SUN09.

**Was the comparison fair?**
All four methods used the same ResNet-18, learning rate, batch size and 5,000 steps, with every domain held out in turn and three seeds each.

**Was this a solo project?**
No, it was a team project built on top of DomainBed.

**What is DomainBed?**
An open-source PyTorch suite from Facebook Research with benchmark datasets and many domain generalisation algorithms; DC-SAM was added as one more algorithm in it.
