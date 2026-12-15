---
sitemap: false
layout: post
last_modified_at: 2026-12-13
correction: "The old deadline, maximum penalty and blanket recordkeeping claim conflated different obligations. This revision distinguishes system logs from customer communications. I narrowed the rollback prediction, corrected the Neon acquisition timeline and distinguished a pinned API version from universal backward compatibility."
title: "What Becomes Infrastructure"
seo_title: "What Becomes Infrastructure: AI Data Contracts & Rollback"
date: 2026-04-28
category: "properties-series"
description: "A deployment can roll back while a bad write survives. Which guarantees can platform teams supply, and what still belongs to the application?"
series: "the-properties-that-survive"
tags: [architecture, data, production]
image:
  path: /assets/images/og/blog-what-becomes-infrastructure.png
  width: 1200
  height: 630
  alt: "What Becomes Infrastructure"
---

One lesson from [the fifty-year stack](/blog/the-fifty-year-stack/) is that a database can acquire a feature that used to require a separate product. Postgres users can index a JSON document without moving it to another database.

Does the same thing happen to [ground truth](/blog/ground-truth-as-foundation/), [provenance](/blog/the-provenance-imperative/), [contracts](/blog/contracts-as-infrastructure/) and [reversibility](/blog/reversibility-as-default/)? Which of those can I get by picking a platform, and which will someone on my team still have to design?

## What is already commoditizing

**Reversibility has a head start.** A [Kubernetes Deployment](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) keeps a rollout history and lets an operator go back to a previous revision. Exceeding the progress deadline reports a problem. The deployment controller doesn’t automatically undo the rollout.

Even a perfect application rollback leaves a question for the database owner. Which writes did the bad release make, and which later writes depended on them?

**Contracts are partially there.** [Stripe’s versioning model](https://docs.stripe.com/api/versioning) lets callers choose when to test a breaking change. Schema registries can check compatibility rules. Both leave room for a producer to change what a field means while preserving its type.

But data contracts (the Tessera model where consumers register dependencies on schema fields, producers see who depends on them, and breaking changes require acknowledgment) are still early. Most teams still discover breaking schema changes from the 3am page, not from a contract system. The gap is specific: deployment contracts are commoditized. Data contracts are not.

The pressure from AI accelerates this. When human engineers change schemas, the rate of change is bounded by human velocity: a few changes per sprint. When AI agents modify data pipelines, they can make dozens of changes per day, each one a potential contract violation. The surface area for breaking changes scales with agent velocity. The 3am page cannot scale with it. Automated contract enforcement will have to.

## What still requires deliberate investment

**Ground truth is not commoditized.** Data quality tooling exists: Great Expectations, Monte Carlo, Soda, and built-in quality monitoring in Databricks and Snowflake. The tooling is there.

But the full metrological chain (immutable sources at the bottom, documented derivations, quantified uncertainty, continuous verification) barely exists outside of metrology itself. Most organizations bolt data quality checks onto existing pipelines rather than building immutable source-of-truth layers. The checks catch anomalies after the fact. They do not prevent derived data from drifting invisibly from its source.

AI makes this worse. Models trained on derived data with no traceability back to source distribute error across billions of parameters. RAG systems that extract and summarize ground truth produce game-of-telephone effects. Each derivation step introduces noise that is indistinguishable from signal. The pattern repeats: [LIBOR, Boeing's MCAS, the Post Office's Horizon](/blog/ground-truth-as-foundation/), systems where the ground truth was absent, fabricated, or ignored. Each failed catastrophically. Each was treated as reliable until it was not.

Data quality monitoring will become standard platform infrastructure within three years. The deeper problem — immutable sources with documented derivations — will not. That requires design, not tooling.

**Provenance is the furthest from infrastructure.** Lineage tools exist: OpenLineage provides an open standard, Marquez implements it, Google's SLSA framework defines provenance for software supply chains. The tooling is real.

But adoption is low and scope is narrow. SLSA addresses build provenance — where a binary came from — but not data provenance or decision provenance. OpenLineage tracks pipeline transformations but not model reasoning. Decision audit trails for AI systems barely exist outside of regulated industries. The few that do exist depend on agents voluntarily recording their decisions, which means gaps wherever an agent skips the step. Per-output provenance (storing `model_id`, token counts, and response metadata on every AI output) is technically straightforward but organizationally rare, and no standard equivalent of SLSA exists for AI decision provenance.

The [European Commission’s timeline](https://digital-strategy.ec.europa.eu/en/faqs/navigating-ai-act) lists December 2, 2027 for Annex III high-risk uses and August 2, 2028 for systems covered through the regulated product rules. The [logging provisions](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng) concern automatically generated logs under the relevant party’s control. Treating every model output as a regulated customer communication goes well beyond that.

Provenance will become compliance infrastructure first, driven by regulation, then general infrastructure, driven by operational need. It is the slowest to commoditize because it requires organizational discipline, not just tooling.

## The absorption forecast

The absorption pattern suggests specific predictions. Each is falsifiable.

**Reversibility.** My April 2029 test is whether a team can configure a managed deployment to stop and revert a bad canary on an application metric without writing its own rollout controller. I’d evaluate recovery of changed data separately.

**Contracts** will split. API and deployment contracts are already commoditized. Data contracts will become platform features within three to five years. Databricks, Snowflake, or a major cloud provider will ship native schema contract enforcement — not just schema validation, but dependency tracking and breaking-change coordination. The pressure from AI agents making changes at machine speed will force this. The question is whether the platform vendors build it or acquire it.

**Ground truth** will be partially absorbed. Data quality monitoring is already a platform feature. But the harder problem — defining what "correct" means, not just detecting when it is wrong — has no obvious automation vector. Version control became infrastructure because git won. Testing became infrastructure because CI/CD pipelines made it automatic. Ground truth has no equivalent. You cannot automate the design decision that says "this metric traces to an immutable source through documented transformations." That judgment is human work, and human work does not become invisible infrastructure. It becomes the thing that distinguishes organizations that take AI reliability seriously from those that do not.

**Provenance** may spread fastest where someone already has to reconstruct a decision for an outside reviewer. I expect it to stick when an engineer can use the same record to explain why a Tuesday deployment changed Wednesday’s answers.

## How long does a default take?

Whether the absorption timeline I described is too optimistic about reversibility and too pessimistic about provenance. Reversibility as platform infrastructure assumes that organizations will actually use the rollback mechanisms they have access to. Kubernetes has had rolling updates for years. Most teams I have worked with still deploy by pushing to main and hoping. The infrastructure being available does not mean the practice is absorbed. There may be a gap between "the platform supports it" and "the team does it" that is larger than I am accounting for.

On the provenance side, regulation may force the timeline faster than I expect. But compliance-driven provenance is not the same as useful provenance. GDPR created a rush of cookie consent banners: technically compliant, practically useless, and universally despised. If the AI Act's logging requirements produce the provenance equivalent of cookie banners — recording what is legally required rather than what is operationally useful — then provenance will be "adopted" without being absorbed. Whether compliance-driven provenance captures the right things or just the legally mandated things is a question I cannot answer yet.

Whether the four properties are the right four. Ground truth, provenance, contracts, and reversibility emerged from studying what survived across fifty-year systems. But survivorship bias applies to properties too. There may be a fifth property — composability, or observability, or something I have not named — that the surviving systems also share and that I have not isolated because I was not looking for it.

---

In 2009, a meetup helped popularize NoSQL. Sixteen years later, [Databricks announced its agreement to acquire Neon](https://www.databricks.com/company/newsroom/press-releases/databricks-agrees-acquire-neon-help-developers-deliver-ai-systems). A relational database with document support was a perfectly reasonable place to build something new.

The properties that survive are the ones that become invisible. Version control was an argument in 1990. It is infrastructure now. Automated testing was an argument in 2000. It is infrastructure now. Reversibility, contracts, ground truth, and provenance are at different stages of the same transition. The measure of success is whether, in five years, arguing for them feels as unnecessary as arguing for version control.
