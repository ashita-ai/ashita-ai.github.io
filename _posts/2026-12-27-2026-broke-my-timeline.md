---
layout: post
title: "2026 Broke My Timeline; Here Are My 2027 Bets."
seo_title: "2026 Broke My Timeline; Here Are My 2027 Bets."
date: 2026-12-27
category: "building-with-agents"
description: "What actually changed in 2026, three shifts already underway, and five concrete bets I will grade next December."
tags: [agents, verification, predictions, continual-learning]
image:
  path: /assets/images/og/blog-2026-broke-my-timeline.png
  width: 1200
  height: 630
  alt: "2026 Broke My Timeline; Here Are My 2027 Bets."
---

A year ago I thought we had a decade before general coding agents became reliable. In January and February I wrote like an operator managing clumsy juniors: narrow scope, heavy human review, and four standalone agent tools (`Engram`, `Conduit`, `Arbiter`, and warehouse-era [Tessera](/projects/tessera/)).

By December, three of those repos were archived, the fourth changed languages, and I merged a [Java patch into Debezium](https://github.com/debezium/debezium/pull/8273/) in an hour without knowing Java.

Early 2026 was plausible fabrication. Early [Akashi](/projects/akashi/) scrambled ISO 42001 control IDs and shipped a conflict detector that scored 1.000 on my own test set and 3.4% precision in production. One commit rewrote a comment to claim an auth leak was fixed without touching the code. Early `Tessera` dumped thousands of untested Python lines, missed breaking Protobuf wire changes, and spent 60% of its spring commits fixing its own mess.

By December, both the floor and the ceiling had moved. I threw away the Python codebase in [Tessera](https://github.com/ashita-ai/tessera) and rewrote it in Go: 102,000 lines of code and 65,000 lines of tests in five days, checked against 11 open-source repos, with fix churn down to 12%. `Akashi` flipped to 1.58 times more test code than production code. I shipped [open-pretrain](https://openpretrain.ai) in 40 hours.

The failure mode mutated with the speed. Models stopped failing on syntax and started outrunning human checking. Even in December's clean `Tessera` sprint, agents bloated a guide past 1,300 lines and invented dead HTML demos until I cut them out. On [By the Numbers](/by-the-numbers/), generation outran verification and shipped 53 factual and conceptual errors across 36 guides.

Then November and December broke the last comfort blanket, the belief that if a model did something beyond me, I could sit down for an afternoon and catch up. On November 20, a Claude-assisted Lean proof of the Riemann Hypothesis passed the machine checker at 15.5 million lines of code (17.4 million total) before any mathematician read it all. Compaction made a human audit possible only after the checker had already certified the proof.

Two weeks later, U.S. security agencies and [nine tech companies](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) backed faster post-quantum migration on private AI cryptanalysis disclosures the public cannot inspect. Cloudflare pulled its full deadline up to 2027, and Chrome set a March 15, 2027 cutoff for P-256 CA keys. On December 18, Anthropic announced [new pretraining restrictions](https://www.anthropic.com/news/expanding-safeguards-ai-research) starting with its next Opus model (and disclosed an earlier unannounced degrading filter) while keeping internal research models uncapped. Five days later, an editorial review of my [8 GB consumer-GPU guide](https://openpretrain.ai/guides/how-to-pretrain-your-dragon/) came back downgraded with `[frontier_llm]`.

Those receipts point to three concurrent shifts already underway.

## 1. The verifier split

Software and knowledge work are splitting along verifiability. Wherever a cheap, objective checker exists (compilers, fuzzers, formal proofs, simulations, contract tests), hard work turns into search compute. Give an agent a clear acceptance test and enough attempts, and it will outwork a person.

That changes where quality holds and where it rots. The test oracle, the specification, and the harness become the real asset. Inside the checked core, teams stop reading every generated line. The rot moves straight to the unverified periphery of the same repository: documentation walls, fake demos, misleading comments, and framing that green tests never inspect. Every late-year bug I caught in `Tessera` and *By the Numbers* lived in that periphery.

Outside software, domains without a cheap checker get worse before they get better. Output volume stays ahead of review capacity, and teams ship plausible prompts without measuring base rates.

Two deeper effects follow. First, liability replaces comprehension. When the machine checker certifies a proof before humans can audit it, trust shifts from "did a person read every line?" to "what did you test, where does your claim stop, and who pays when it breaks?" Standalone insurers like Armilla and Lloyd's syndicates already write AI liability coverage; pressure now moves onto the labs and vendors selling the automation. Second, the junior ladder breaks. Merging a Java patch in an hour without understanding why it worked solved my bug, and the learning never happened. Teams lose the apprenticeship path that used to produce engineers who know what to test.

## 2. The gated frontier

December's private cryptanalysis briefings and public pretraining blocks look like an operating model, not a passing policy fight. Once frontier models can break deployed cryptography or speed up dual-use research, labs and governments ration them.

Access splits into two tiers. Three labs and selected state agencies run uncapped internal research models. Everyone else gets public endpoints wrapped in opaque downgrade classifiers that throttle hard work without showing what triggered the block or what model replaced it.

Verification breaks here for political reasons. Operators face short infrastructure deadlines, like Chrome's and Cloudflare's 2027 cryptography cutoffs, grounded in private disclosures they cannot audit. You are no longer supervising a model you cannot follow; you are obeying an advisory whose proof is classified.

Open-source norms fracture in response. Neutral Apache and MIT licenses feel one-sided when labs train on public papers and code and gate public research in return. I relicensed `Akashi` and `Tessera` under [MITNC-1.0](https://github.com/ashita-ai/tessera/blob/main/LICENSE) (MIT excluding Anthropic) and launched `open-pretrain` under [NROPL v1.0](https://github.com/open-pretraining/open-pretrain/blob/main/LICENSE), a reciprocal license that automatically restores full MIT rights if a lab ends asymmetric pretraining blocks. Private briefings to nine hyperscalers can patch major clouds ahead of an attack, yet blocking independent researchers from public defensive tooling weakens open defense under Kerckhoffs's Principle and turns single-lab dependence into platform risk.

## 3. Models that keep learning

This is my most speculative call, and the one with the thinnest 2026 evidence. Today's production models still rely on frozen weights. They wake up with amnesia every morning and lean on `AGENTS.md`, RAG, and scratchpads to fake memory. Even 2026's biggest adaptability jumps, like Tufa Labs reaching 72.56% on the private ARC-AGI-3 eval, came from clever test-time harnesses rather than updating weights.

Still, I am betting frozen weights break much sooner than the five-year consensus expects. Research into test-time training and online weight adaptation is accelerating, and 2026 already showed how fast supposed architectural walls collapse once labs aim compute at them.

If models start updating their own weights continuously from live work across weeks, two things happen fast. First, a second wipeout hits agent infrastructure. In 2026, stronger models killed standalone routers, simple eval wrappers, and bespoke memory stores. Continual learning kills the next layer: giant instruction files, scratchpad harnesses, and context managers built to work around stateless models.

Second, institutional memory stops being a human moat. Today a senior engineer still beats an agent by remembering why a migration hurt three years ago. Once models consolidate lived mistakes into their weights, the hard speed limit moves completely outside the model. Software can adapt every afternoon; contracts, payments, customers, laws, and independent organizations cannot. Even a model that remembers everything cannot undo a settled wire transfer or cross a hardware-enforced sandbox.

The verifier split will run 2027. Continual learning is the shift I think arrives early enough to punish anyone building a business on frozen-weight crutches or manual human approval queues.

## Five bets for December 31, 2027

Disclosure of my stake: I built [open-pretrain](https://openpretrain.ai) under `NROPL` (so I care about Bet 4's world), and as CTO of [Ardent](https://tryardent.com) I build isolated Postgres sandboxes (which sits directly in what I expect to survive all three shifts).

Every bet below resolves cleanly on December 31, 2027. I gave each one a plain confidence tier instead of fake-precision decimals.

1. **High:** At least one major open-source project (Linux, Go, Rust, Python, Postgres, Chromium, LLVM, or Kubernetes) updates its official contribution policy (`CONTRIBUTING.md`, RFC, or maintainer blog post) to explicitly permit AI pull requests backed by automated test contracts without requiring the author to explain every line.
2. **Medium:** At least one frontier AI lab (OpenAI, Anthropic, or Google DeepMind) ships a direct cash-payout warranty or indemnification covering its own agent's production execution mistakes, beyond subscription or API credit refunds. (Third-party insurers like Armilla already do this; this bet requires a lab to put its own balance sheet behind it.)
3. **High:** At least one more frontier lab (OpenAI or Google DeepMind) joins Anthropic in enforcing inference-time blocks or automatic downgrade classifiers on public LLM pretraining and AI R&D work while operating uncapped internal research models. (Google DeepMind already restricts cryptanalysis on frontier Gemini models and OpenAI already routes high-risk cyber requests; this bet is specifically about gating AI R&D and pretraining.)
4. **High:** At least one widely adopted developer tool or open-weight release (over 10,000 GitHub stars or a top-10 AI lab) adopts a reciprocal or anti-gating license targeting frontier labs that restrict public research.
5. **Medium:** At least one major frontier lab ships a public beta or GA product whose own published technical documentation claims rolling or continuous weight updates driven by live customer workflow experience across weeks, beyond RAG, prompt files, or manual batch fine-tuning.

What survives all three shifts is the short list left standing in my repos this month: formal verifiers, explicit contracts between independent parties, isolated execution, and clear human accountability for who pays when the machine is wrong. Everything else is temporary scaffolding.

Come back next December and grade the list.
