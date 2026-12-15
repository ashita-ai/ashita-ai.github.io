---
sitemap: false
last_modified_at: 2026-12-13
correction: "I wrongly attributed a claim about factual accuracy to Codd and overlooked existing drift monitoring. Engram is archived."
layout: post
title: "Ground Truth as Foundation"
seo_title: "Ground Truth as Foundation: Preventing Drift in AI Data"
date: 2026-03-24
category: "properties-series"
description: "When the physical kilogram drifted, physicists anchored mass to the Planck constant. Today's AI decisions still rest on drifting ground truth."
series: "the-properties-that-survive"
tags: [data, architecture, governance]
image:
  path: /assets/images/og/blog-ground-truth-as-foundation.png
  width: 1200
  height: 630
  alt: "Ground Truth as Foundation"
related_guides:
  - slug: consensus
    title: "Consensus by the Numbers"
    prompt: "Test clock skew, quorum agreement, and log replay to see what maintaining shared state costs."
---

On November 16, 2018, representatives from sixty nations [voted](https://en.wikipedia.org/wiki/2019_redefinition_of_the_SI_base_units) to redefine the kilogram. For 130 years, the kilogram had been a platinum-iridium cylinder in a vault outside Paris: Le Grand K. Not a reference for the kilogram. The kilogram itself.

Over a century the official copies gained an average of [about fifty micrograms relative to Le Grand K](https://www.nist.gov/si-redefinition/kilogram/kilogram-present). The comparison alone couldn’t tell anyone which mass had changed.

By definition Le Grand K still weighed exactly one kilogram.

The fix was not a better cylinder. It was redefining mass in terms of the Planck constant, a property of the universe that does not drift.

We measure drift in AI systems too. [Databricks publishes drift metrics](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-quality-monitoring/data-profiling/monitor-output) that compare a table with a baseline. What happens when the baseline itself is wrong?

## The pattern

A table can pass every quality check and still be a bad account of what happened. [Edgar Codd’s 1970 paper](https://dl.acm.org/doi/10.1145/362384.362685) argued for insulating users from the physical organization of data. Whether a value corresponds to the world outside the database is a separate question.

When ground truth fails, it fails in one of three ways. The data is correct but means the wrong thing. The data claims to represent reality but does not. Or the data represents one reality and is applied to another. Each has killed people, cost billions, or both.

The Boeing 737 MAX MCAS system relied on a single angle-of-attack sensor. When that sensor failed on Lion Air Flight 610 and Ethiopian Airlines Flight 302, it transmitted data that did not represent the aircraft's physical state. Normal flight, misread as stall. MCAS pushed the nose down. Boeing [informed investigators](https://www.ntsb.gov/investigations/Documents/Response%20to%20EAIB%20final%20report.pdf) they had made "an engineering design error in their initial AOA Sensor Hazard Analysis." Three hundred and forty-six people died because one sensor's output was treated as ground truth without verification.

LIBOR (the London Interbank Offered Rate) underpinned approximately [over $300 trillion in financial instruments](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr667.pdf). Between 2003 and 2012, banks systematically submitted false data. The UK Financial Services Authority documented at least 257 requests by Barclays traders to manipulate rate submissions across three benchmarks. LIBOR was eventually [phased out entirely](https://en.wikipedia.org/wiki/Libor_scandal), too compromised to reform. The ground truth was a coordinated fiction, and over $300 trillion in instruments were priced against it.

The UK Post Office prosecuted over 900 subpostmasters for theft based on the Horizon accounting software. The software had [bugs that created phantom shortfalls](https://en.wikipedia.org/wiki/British_Post_Office_scandal). At least thirteen people committed suicide. The [2025 inquiry](https://www.postofficehorizoninquiry.org.uk/) found that senior employees knew the system was faulty and maintained the fiction anyway.

These are not edge cases. They are the pattern. And the pattern is repeating, faster, at greater scale, with less visibility.

## The compound

Traditional software fails when ground truth is wrong. AI fails differently: it learns from the failure and propagates it.

IBM spent approximately $4 billion acquiring healthcare data and analytics companies to build Watson Health. Watson for Oncology, the division's flagship product, was trained on synthetic cases from a small number of oncologists, not real patient data. It produced ["unsafe and incorrect" treatment recommendations](https://www.statnews.com/wp-content/uploads/2018/09/IBMs-Watson-recommended-unsafe-and-incorrect-cancer-treatments-STAT.pdf), including recommending a drug with a black box warning against the patient's exact condition. IBM sold the division, reportedly for approximately $1 billion. The ground truth the model learned from did not represent the reality it was deployed against.

Curtis Northcutt and colleagues [found](https://arxiv.org/abs/2103.14749) that at least 6% of ImageNet's validation labels are wrong. These are the benchmarks the field uses to rank models. The researchers found that lower-capacity models can outperform higher-capacity ones when test sets contain mislabeled data: the models ranking highest on standard benchmarks may simply be the ones that learned the label errors most precisely.

A database with a corrupted record has a localized problem. A model trained on corrupted data has a systemic one, distributed across billions of parameters, impossible to localize, difficult to detect.

This compounds. Most AI memory systems and RAG pipelines extract "important" facts from raw data, then discard the original. Each extraction introduces errors. Each summarization loses detail. The [HaluMem study](https://arxiv.org/abs/2511.03506) found memory system accuracies below 56%. After a few passes, the derived knowledge bears little resemblance to the original.

And when a database has a type mismatch, it throws an error. When an LLM encounters something outside its training data, it generates a plausible response with high confidence. There is no error code for "this is fabricated." The system proceeds because nothing technically failed.

## What is coming

Models are getting better at sounding right. Ground truth is not getting better at being right. The gap is widening.

AI is moving from "assistant you might check" to "system that makes decisions." A New York lawyer [cited six fake cases](https://en.wikipedia.org/wiki/Mata_v._Avianca,_Inc.) generated by ChatGPT in a federal court filing. The cases did not exist. The citations were fabricated. The lawyer submitted them because the model presented them with the same confidence as real citations. The ground truth was never checked because the output looked exactly like ground truth.

Three things make the next few years worse.

First, the training data for the next generation of models is being poisoned by the current generation. Ilia Shumailov and colleagues [demonstrated](https://www.nature.com/articles/s41586-024-07566-y) in Nature that training on AI-generated data causes "irreversible defects" where "tails of the original content distribution disappear." As AI-generated content floods the internet, models increasingly train on their own outputs. The ground truth (human-generated data) is being diluted by approximations of itself. Shumailov warned: "The value of data collected about genuine human interactions with systems will be increasingly valuable in the presence of content generated by LLMs in data crawled from the Internet." Ground truth derived from human observation and failure, not generated by the model it governs, becomes the scarcest resource in the system.

Second, the paradigm will shift. Transformers will give way to something else. Embedding-based retrieval will be replaced. The [vector databases and agent frameworks](/blog/the-properties-that-survive/) being built right now are coupled to the current architecture. When the architecture changes, all of it breaks. What survives the shift is not the model or the framework. It is the data underneath, if it means what it says it means.

Third, someone has to reconstruct a decision after the underlying data changes. A pointer to the current row tells me where to look. A pointer to the version used at the time tells me what the system saw.

## What survives

Ground truth works when it has four sub-properties: immutable sources at the bottom (raw records that do not drift), documented derivations from source to output (every derived fact traces to the record it came from), quantified uncertainty (the system knows whether a value was directly observed, pattern-extracted, or inferred), and continuous verification (data contracts, schema validation, automated checks that run on every change, not once at design time). The International Vocabulary of Metrology [defines traceability](https://jcgm.bipm.org/vim/en/2.41.html) as "a documented unbroken chain of calibrations, each contributing to the measurement uncertainty." Without it, ground truth degrades into opinion.

Two of these (derivations and verification) get their own posts later in this series, as [provenance](/blog/the-provenance-imperative/) and [contracts](/blog/contracts-as-infrastructure/). The point here is that they all sit downstream of immutability. If the bottom layer drifts, nothing built on top of it can be trusted, no matter how well the rest is engineered.

In [Engram](/projects/engram/), an experiment I’ve since archived, I kept verbatim conversations separate from extracted facts and inferences. The transcript can settle what someone said. It can’t settle whether they were right.

## Where does interpretation begin?

Where is the boundary between evidence and interpretation? A document can stay fixed while a new embedding model changes which passages a search returns. That makes a retrieval result a particularly poor substitute for a source record.

Whether ground truth is achievable for generated content. Metrological traceability works because physical constants do not change. LLM outputs are generated, not measured. There is no Planck constant for language. Verifying every claim an LLM makes is the bottleneck that makes AI useful in the first place.

Who gets to challenge a record that passes every automated check? A customer disputing a charge might be the only person with evidence that contradicts it.

---

Retiring Le Grand K gave scientists a reference they could reproduce independently.

For a refund, a hiring decision or an insurance appeal, there’s no physical constant to reach for. The next best thing is to preserve the evidence and make room for someone to challenge it.
