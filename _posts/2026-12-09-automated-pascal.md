---
layout: post
title: "Automated Pascal"
date: 2026-12-09
category: "architecture"
description: "In 1656, Blaise Pascal apologized for writing a long letter because he lacked the leisure to make it shorter. Automated Pascal spends machine compute upfront to do that hard editing work, keeps the sharp transients instead of flattening them, and audits the compressor so you know what got dropped."
series: "second-place"
tags: [attention, comprehension, agents, evals]
---

On December 4, 1656, near the close of his sixteenth [*Provincial Letter*](https://fr.wikisource.org/wiki/Les_Provinciales_%28Vall%C3%A9e%29/16), Blaise Pascal apologized to his readers: "I have made this longer only because I did not have the leisure to make it shorter."

Pascal was writing public arguments for busy Parisians, not academic treatises. Dumping every citation and tangent onto the page was fast; it shifted the sorting burden onto the reader. Cutting an argument down to its load-bearing core without dulling its edge required extra hours upfront. For 370 years, brevity functioned as a rough proof that someone spent real care on your behalf.

Large language models broke that signal from both ends. Ten pages of fluent prose and a five-bullet executive summary now cost almost nothing. Meanwhile, as I argued in [The Supervisor Was Supposed to Be Smarter](/blog/the-supervisor-was-supposed-to-be-smarter/) and [Bonded Experts](/blog/bonded-experts/), machines are generating code, proofs, and analysis faster than any person can read, while human attention stays capped at twenty-four hours a day ([All the Attention in the World](/blog/all-the-attention-in-the-world/)).

That is where the idea of **Automated Pascal** comes from. Instead of slapping a cheap summary on top of a pile of machine output, Automated Pascal spends heavy machine compute upfront to do the hard, slow editing Pascal lacked the leisure for: running claims against external tools, hunting down the one edge case that breaks, discarding everything that passed cleanly, and handing a human the shortest honest artifact that still preserves every sharp edge.

## Smooth summaries vs. sharp transients

AI compression is genuinely useful right up to the point where **smoothness feels like clarity even when it hides the only detail that mattered.**

Music engineering solved this exact distinction decades ago with two tools that map cleanly onto attention: dynamic range compressors and filters.

A dynamic range compressor narrows the gap between the loudest peaks and the quietest background, and then applies **makeup gain** to lift the quiet parts up to the same volume. Used with taste (a gentle ratio and a slow enough attack that the initial transient survives), it makes a track punchy and clear in a noisy car. Cranked to brickwall limiting, the famous [Loudness War](https://www.soundonsound.com/techniques/end-loudness-war), it crushes every peak flat and lifts the quiet mud to match. The whole track sits at one uniform, ear-fatiguing volume, and all structural contrast disappears.

Standard AI executive summaries are brickwall limiters with heavy makeup gain. They do not just dull the high-surprise outlier (the weird edge case, the failing invariant, the assumption that cracks); they lift four mundane, passing details up to the exact same bolded level of importance. Everything reads smoothly while the signal blends into the floor.

Audio filters expose the second failure mode. A good filter does not pretend to keep everything; it declares a cutoff and trims mud or fizz outside its band so the mix breathes. Yet as I modeled in [Synthesis by the Numbers](/by-the-numbers/synthesis/), if you crank a classic four-pole low-pass ladder filter's resonance up to `k = 4`, it stops merely shaping the input signal and starts self-oscillating, singing its own pitch. An over-tuned summarizer or sycophantic model does the same thing: you think you are listening to reality, when you are actually hearing the filter's own resonance.

Automated Pascal keeps the transients intact. Instead of giving you five soothing bullets, the workflow runs adversarial checks before you ever look, surfacing only the counterexample that cracked or handing you a pushable model (like the browser tools in [By the Numbers](/by-the-numbers/)) where you can feel where a system bends.

## What the compute trade actually buys

Spending heavy machine compute upfront always draws the same pushback: a human brain runs on 20 watts, while AI data centers draw gigawatts. That comparison is true per watt and misleading per finished artifact, because it leaves out time.

Take building one interactive guide in [By the Numbers](/by-the-numbers/). Researching, writing, coding ten browser simulations, and fact-checking one guide by hand takes roughly 100 skilled human hours. Counting consistently on a comparable basis (you eat roughly 2,000 kcal a day whether you write a guide or take a nap, and the national grid hums either way), the brain's ~20 watts across 100 hours is about **2 kWh**, plus ~5 to 15 kWh of workstation electricity.

Now price the AI side. Drafting and running four verification subagents on one guide uses roughly 1 to 2 million total tokens: about 0.5 to 3 kWh of inference electricity based on 2025 benchmarks ([Google](https://arxiv.org/abs/2508.15734), [Epoch AI](https://epoch.ai/gradient-updates/how-much-energy-does-chatgpt-use)), plus roughly 0.3 to 2 kWh of amortized training energy anchored to [Meta's Llama 3.1 405B](https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/MODEL_CARD.md) across tens of trillions of lifetime tokens (a conservative upper bound, since frontier models serve far more tokens over their lifespan). Total datacenter electricity lands around **1 to 5 kWh** (roughly 3 to 13 kWh in primary-energy equivalent), plus the hours I still spend steering and verifying.

Say it plainly: **energy is close to a wash; human hours are not.** A hand-written guide saves readers the exact same time once it exists. What Automated Pascal actually saves is the ~100 author hours minus my steering time, which is why the guide (or a thoroughly audited PR review) gets made at all instead of dying on a backlog because nobody had three spare weeks.

## How to audit a compressor

Even when the time trade works, Automated Pascal leaves one hard problem: whenever a workflow compresses 10,000 lines of diff or research down to five findings, you are trusting the filter's taste on what counted as a transient versus mud. How do you know the compressor did not drop the one detail that mattered?

You cannot wait for hindsight, and as I traced in [Confidence Is Not a Signal](/blog/confidence-is-not-a-signal/), a smooth, certain-sounding summary tells you nothing about accuracy. Auditing a compressor on day one takes three concrete habits:

1. **Make the artifact declare its cutoff.** Just as a good audio filter declares its cutoff frequency, every Automated Pascal output should state explicitly what it checked and what it threw away: *"4,212 claims checked, 4,207 passed, 5 shown,"* or *"49 buttons and 15 sliders swept at desktop and mobile widths; 2 overlaps surfaced."* A summary that hides its denominator is asking for blind trust.
2. **Plant known bugs and measure recall.** Treat summarizers like mutation testing. Seed deliberate edge cases, broken links, or subtle invariant violations into the raw input and check whether the compressor actually surfaces them. That gives you a measured recall number instead of a vibe check, and exposes blind spots before they hit production.
3. **Pull random raw samples.** Unannounced, inspect a small percentage of the raw, uncompressed diffs, logs, or transcripts yourself. Sampling the raw stream is how you notice the moment a filter stops passing reality and starts singing its own pitch.

In high-stakes domains, those three habits sit right alongside [bonded experts](/blog/bonded-experts/) and external verification: you do not trust a summarizer because it sounds calm, you trust it because its cutoff is visible, its recall is tested, and its misses carry a real price.

## What I am still figuring out

**Whether useful zero-stakes explanations help or quietly dull us.** If an LLM hands me a crystal-clear explanation that sharpens my own mental model of a system, does it matter whether the model truly understands it (a question I wrestled with in [What We Called Pattern Matching](/blog/what-we-called-pattern-matching/))? Or does leaning on explanations from an entity with zero stakes slowly train me to accept smooth plausibility in place of hard-won truth? I genuinely do not know yet.

**When planted tests stop catching real misses.** Mutation testing a compressor catches the classes of bugs you already know how to plant. It does not catch the novel failure mode nobody thought to seed. Keeping the test suite ahead of real-world drift is its own ongoing tax.

**What happens when everyone runs Automated Pascal at once.** Saving 90 author hours per artifact only pays off if people spend those hours thinking harder rather than flooding each other with ten times more artifacts for someone else's compressor to chew through.

---

Pascal's apology worked because making something short used to prove someone spent real care on your behalf. Automated Pascal tries to rebuild that bargain with machine compute: preserve the sharp transients instead of brickwall-limiting them with makeup gain, trade a few kilowatt-hours for weeks of scarce human hours, and audit the cutoff before trusting your twenty-four hours to the summary.
