---
layout: page
title: "Conflict detection data"
permalink: /assets/data/conflict-detection/
description: "Blind labels and an authored teaching set for the conflict-detection post."
---

Companion data for [The Detector That Said Yes to Everything](https://ashita.ai/blog/the-detector-that-said-yes/).

The post argues that a hand-written evaluation suite can only check whether a
prompt matches the picture its author had in mind, and that the way out is to
label what the system actually did, after the fact, blind. It reports a set of
numbers from doing that. These files are here so you can check them, and so you
can try the labelling task yourself.

**December 13, 2026.** I withdrew the text of the 192 real decision pairs pending a review of publication permissions. The remaining files let you check the original detector counts and practice labeling synthetic examples. They cannot reproduce a new judge’s results on the original text.

- [`conflict-labels.csv`](/assets/data/conflict-detection/conflict-labels.csv) — 2,772 blind labels, no text
- [`teaching-set.jsonl`](/assets/data/conflict-detection/teaching-set.jsonl) — 60 authored pairs across ten failure modes

---

## 1. `conflict-labels.csv`: original detector counts and feature scores

2,772 rows, one per scored decision pair. No decision text at all, which is why
this file covers the whole corpus rather than a scoped subset.

| column | meaning |
|---|---|
| `pair_id` | identifier for a pair in this snapshot |
| `gold_label` | blind four-way label: `contradiction`, `supersession`, `related_not_contradicting`, `unrelated` |
| `detector_relationship` | what the shipped detector said about this pair |
| `topic_similarity`, `significance`, `outcome_divergence`, `confidence_weight`, `temporal_decay` | the scorer's features |
| `decision_type_a`, `decision_type_b`, `agent_a`, `agent_b` | roles and decision categories |
| `same_project`, `same_agent`, `days_apart` | structural metadata |
| `severity`, `category`, `scoring_method` | detector metadata |
| `len_a`, `len_b` | decision text length in characters |
| `in_recoded_subset` | historical flag for membership in the withdrawn subset |

What you can reproduce from this file alone:

- The base rate. 93 contradictions in 2,772 pairs, 3.35%.
- The central finding. The detector said `contradiction` for 2,711 of 2,772
  pairs, 97.8%, of which 92 matched the blind labels. Precision 3.39%, recall 98.9%.
- Every feature AUC. Rank AUC with midrank ties, Hanley–McNeil intervals:
  `temporal_decay` 0.728, `topic_similarity` 0.616, `significance` 0.601,
  `confidence_weight` 0.584, `outcome_divergence` 0.434. Two of those are worth
  a second look. `outcome_divergence` is *inverted*, with an interval that
  excludes 0.5, and the strongest feature in the scorer is a staleness weight.
- The precision arithmetic at a 3.35% base rate, and why F1 picks the wrong
  judge when the majority class is 96.65% of the data.

**Snapshot 2026-08-12.** Feature columns are mutable in the source system, and
39 of these rows were rescored after the labelling run. Treat any AUC you
compute here as a property of this snapshot, not of the pipeline in general.

## 2. `teaching-set.jsonl`: 60 authored pairs

Synthetic, hand-designed, no real data. Fields add `class` and `why`.

This one exists because the interesting thing about the task is not that it is
hard for models. It is that it is hard for people, and in a specific direction:
readers reliably call a supersession a contradiction. The set is deliberately
enriched, with 12 contradiction, 18 supersession, 26 related_not_contradicting
and 4 unrelated, and organised by the failure modes actually measured in production:

| class | what it tests |
|---|---|
| `binding_collision` | same named parameter, two values. A real contradiction |
| `genuine_reversal` | a live position actually reversed |
| `explicit_supersession` | the later decision says it replaces the earlier |
| `silent_supersession` | it replaces without saying so. Hard |
| `layer_confusion` | both say "access control"; one is route-level, one row-level |
| `diagnosis_then_repair` | one finds a defect, one fixes it |
| `measurement_vs_shipping` | one measures a rate, one ships a change |
| `surface_negation` | "no new vulnerabilities" vs "known vulnerabilities exist". Both true |
| `scope_disjoint` | same vocabulary, different subsystem |
| `unrelated_high_similarity` | dense shared jargon, no shared question |

Try `silent_supersession` and `surface_negation` before reading the labels.

---

## Provenance and license

Labels are LLM-generated, blind: each rater saw the two decision texts and
structural metadata, never the detector's verdict. An independent 200-pair
re-rate agrees at Cohen's kappa 0.766 for contradiction-versus-rest, with the second rater marking 5.7% of the first rater’s negatives positive.
That is disagreement, not a measured error rate against truth. **These labels are a noisy reference, not
ground truth.** Every precision figure derived from them inherits that noise.

The CSV and the authored teaching set are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
