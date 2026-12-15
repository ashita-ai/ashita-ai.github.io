---
sitemap: false
last_modified_at: 2026-12-13
correction: "I treated allegations about appealed coverage denials as evidence of model error, overlooked Google’s public diagnosis and placed SLSA after Log4Shell. I also overstated what the replication studies and a decision log can establish."
layout: post
title: "The Provenance Imperative"
seo_title: "The Provenance Imperative: Data Lineage for AI Systems"
date: 2026-03-31
series: "the-properties-that-survive"
category: "properties-series"
description: "Anachronistic titanium white exposed a $45 million art forgery ring. Without lineage back to source facts, AI systems sell claims nobody can verify."
tags: [data, governance, security]
image:
  path: /assets/images/og/blog-the-provenance-imperative.png
  width: 1200
  height: 630
  alt: "The Provenance Imperative"
---

In 2008, forensic analysts found titanium white in a painting attributed to Heinrich Campendonk and dated 1914. Titanium white was not available as an artist's pigment until the early 1920s. A single anachronistic pigment trace collapsed an entire provenance fiction.

Wolfgang Beltracchi had not copied existing paintings. He created new works in the styles of Max Ernst, Fernand Léger, Heinrich Campendonk, and others, filling gaps in artists' known catalogs with plausible undiscovered works. He and his wife fabricated ownership histories dating to the 1920s, photographed the fakes with a period camera, and framed them in authentic vintage frames. A German court convicted Beltracchi relating to [14 works sold for $45 million](https://en.wikipedia.org/wiki/Wolfgang_Beltracchi), but the true scale is believed to be hundreds of works over decades. The art was competent. The provenance was the product.

Across New York, the Knoedler Gallery (founded 1846, the oldest commercial art gallery in the United States) had spent seventeen years [selling approximately 40 forged Abstract Expressionist paintings](https://en.wikipedia.org/wiki/Knoedler) from a dealer who claimed they came from an anonymous collector. No exhibition history. No prior publication. No documented ownership chain. The operation generated approximately [$80 million in sales](https://news.artnet.com/art-world/glafira-rosales-knoedler-art-fraud-1018190). Knoedler closed permanently on November 30, 2011. A 165-year-old institution destroyed because it sold works without verifiable provenance.

The paintings were not the problem. The provenance was the problem. Without it, nothing else mattered.

Every AI system deployed today has the same structural vulnerability. The outputs look competent — fluent text, plausible code, confident recommendations. But ask how the system produced a specific output and you are in the same position as the collectors who bought Beltracchi's paintings: holding something that looks right with no way to verify that it is.

## The pattern

Provenance — the ability to trace how you got here — predates software. The domains are different. The failure mode is the same.

Chain of custody records who collected, handled and stored an item of evidence. In US federal courts, [Rule 901](https://www.law.cornell.edu/rules/fre/rule_901) asks for enough evidence to support a finding that the item is what its proponent claims. A missing handoff can make that harder to establish.

In science, provenance is reproducibility. C. Glenn Begley and Lee Ellis at Amgen attempted to reproduce 53 landmark preclinical cancer studies. [Only 6 of 53 could be confirmed](https://www.nature.com/articles/483531a). The Open Science Collaboration replicated 100 psychology studies and found [only 36% achieved significant results](https://www.science.org/doi/10.1126/science.aac4716), down from 97% in the originals. Bayer validated [only 21% of published findings](https://www.nature.com/articles/nrd3439-c1) they attempted to build drug discovery programs on. Those results alone can’t tell us whether a failure came from an undocumented step, a false positive or differences between the experiments.

In supply chains, provenance failures kill. In 2008, middlemen in China's dairy supply chain [added melamine to watered-down milk](https://en.wikipedia.org/wiki/2008_Chinese_milk_scandal) to inflate protein readings. Three hundred thousand children were affected. Fifty-four thousand were hospitalized. At least six infants died. The dairy companies could not trace their inputs to their actual sources. As of 2018, Chinese parents [still widely distrusted domestic formula](https://qz.com/1323471/ten-years-after-chinas-melamine-laced-infant-milk-tragedy-deep-distrust-remains). The provenance failure created a trust deficit that persists across a generation.

A good record gives the next person a chance to check the work. They may still find a mistake.

## The software supply chain

Software learned this the hard way, twice in two years.

The SolarWinds attack (discovered December 2020) compromised the build system for SolarWinds' Orion platform. Russian intelligence [injected malicious code before the code-signing step](https://www.gao.gov/blog/solarwinds-cyberattack-demands-significant-federal-and-private-sector-response-infographic). SolarWinds then digitally signed the compromised build and distributed it as a routine update. The digital signature, meant to be the provenance guarantee, was intact and valid. The build provenance was corrupted upstream of the attestation. Approximately [18,000 customers installed the backdoor](https://en.wikipedia.org/wiki/2020_United_States_federal_government_data_breach), including nine federal agencies.

Log4Shell (disclosed December 2021) was not a supply chain attack. It was a [provenance failure of a different kind](https://en.wikipedia.org/wiki/Log4Shell). A critical vulnerability had existed in the Apache Log4j library since 2013. When it was disclosed, most organizations could not answer a simple question: does our software contain Log4j? The library was a dependency of a dependency of a dependency. The Department of Homeland Security estimated it would take a decade to find every instance.

Google [introduced SLSA in June 2021](https://security.googleblog.com/2021/06/introducing-slsa-end-to-end-framework.html), after SolarWinds and six months before Log4Shell. Build provenance helps answer who produced a particular artifact and how. To find vulnerable deployments you also need to know what went into the artifact and where it ran.

This is what led me to build [Akashi](/projects/akashi/). I was running multiple AI coding agents against the same codebase and kept hitting a specific failure mode: two agents would make contradictory decisions — one choosing connection pooling, the other choosing per-request connections — and neither could explain why. There was no trail. The codebase just accumulated silent contradictions until something broke in CI, and I would spend an hour reconstructing which agent had decided what, when, and based on what context. The problem was not that the agents were wrong. The problem was that I could not trace how they got there. Akashi stores the reasoning, confidence and lineage an agent submits. An agent can still skip the step. A blank trail might mean nobody made a decision, or it might mean nobody recorded it.

## Provenance as architecture

Git is rarely described as a provenance system. It is one.

Linus Torvalds [designed it](https://en.wikipedia.org/wiki/Git) as a content-addressable filesystem where every object is identified by its SHA-1 hash. Each commit hash includes the parent commit's hash, creating a structure where every commit is a function of the entire history that precedes it. If a single bit changes anywhere in the history, all subsequent hashes change. You cannot produce a commit without simultaneously producing its provenance.

This is why git became the universal substrate of software development. Not because it is user-friendly. Because its provenance model makes collaboration possible at scale. Without provenance, concurrent modification of shared state is chaos. With provenance, it is version control.

Nakamoto [defined](https://www.ussc.gov/sites/default/files/pdf/training/annual-national-training-seminar/2018/Emerging_Tech_Bitcoin_Crypto.pdf) a digital coin as "a chain of digital signatures." Strip the transaction history from a Bitcoin and you have nothing. The coin has no existence independent of its provenance. The systems that endure share this structural property: the provenance is not a layer on top. Strip it away and there is nothing left.

Building provenance into AI systems means applying this principle at every transformation step. A training dataset should be content-addressable: change a single record and the identifier changes, just as changing a single line in git changes every subsequent commit hash. A model artifact should be inseparable from the dataset version, hyperparameters, and training run that produced it. A prediction should carry the model version, retrieval context, and prompt that generated it. At each stage, the same structural question: can you strip the provenance and still have something meaningful? If yes, the provenance is documentation. If no, the provenance is architecture. Documentation gets lost. Architecture survives.

## What AI systems lack

A useful test of provenance is what someone can learn from one disputed output.

In a [lawsuit over Medicare Advantage coverage](https://www.statnews.com/2023/11/14/unitedhealth-class-action-lawsuit-algorithm-medicare-advantage/), plaintiffs alleged that UnitedHealth used nH Predict to override clinical judgments. Appealed cases are a selected group. Their reversal rate cannot tell us how often a model was wrong across all patients. For a particular patient I’d want the recommendation, the evidence the reviewer saw and the reason for the final decision.

Google [explained in February 2024](https://blog.google/products-and-platforms/products/gemini/gemini-image-generation-issue/) that Gemini’s tuning for diversity had missed cases where historical accuracy mattered and that the model had become overly cautious in others. Diagnosing that pattern and explaining why one particular image appeared are two different tasks.

The distinction matters when the person asking about the output is also the person affected by it.

A practical place to start is the handoff between a decision and the explanation someone receives. Can the person answering an appeal see the evidence available at the time? The [banking example](/blog/the-compliance-moat/) shows how a perfectly accurate lookup of today’s data can produce the wrong explanation for yesterday’s decision.

## How much lineage can we keep?

Whether useful provenance is achievable at scale. Full provenance for a model trained on hundreds of billions of tokens means hundreds of billions of attribution links. Mechanistic interpretability is making progress — identifying which circuits activate for which outputs — but even complete circuit-level understanding does not produce the causal chain that chain-of-custody or scientific reproducibility require. The more tractable question is whether partial provenance is sufficient: dataset versioning, training run attestation, retrieval source tracking at query time. The answer depends on stakes. A customer service chatbot and a sepsis prediction model require different levels of provenance to be trustworthy. The field has not agreed on what those levels should be, which means most deployments are making an implicit judgment call about what they can get away with.

Whether AI-generated provenance is trustworthy. If you use an LLM to explain its own reasoning, you are asking the system to produce provenance for itself. Git does not explain its own commits. The provenance is structural, not narrative. AI systems that generate natural-language explanations of their decisions may be producing plausible provenance rather than actual provenance, the same way they produce [plausible answers rather than accurate ones](/blog/the-cost-of-being-wrong/).

---

A single pigment trace exposed Beltracchi. A 165-year-old gallery collapsed because it sold works without verifiable provenance. The paintings were competent. The chain of custody was not.

The principle predates every technology involved. Evidence, art, science, food, software, currency: every domain that requires trust requires provenance. AI is not exempt. It is the newest domain where the oldest principle applies.

[Ground truth](/blog/ground-truth-as-foundation/) establishes the foundation: the data means what it says. Provenance traces the chain: every derived fact leads back to its source. Without both, AI systems are selling paintings without provenance — and the collectors, eventually, will check the pigment.
