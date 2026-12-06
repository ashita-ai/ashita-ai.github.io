---
layout: post
title: "Automated Pascal"
date: 2026-12-09
category: "architecture"
description: "Pascal apologized for writing a long letter because he lacked the time to make it shorter. AI broke brevity as a trust signal by making both walls of text and smooth summaries free. Audio compression, honest energy math, and five imperfect filters point to what real attention scaling actually requires."
series: "second-place"
tags: [attention, comprehension, agents, evals]
---

On December 4, 1656, near the close of his sixteenth [*Provincial Letter*](https://fr.wikisource.org/wiki/Les_Provinciales_%28Vall%C3%A9e%29/16), Blaise Pascal apologized: "I have made this longer only because I did not have the leisure to make it shorter."

For 370 years, brevity proved someone spent real work distilling the truth. Large language models broke that signal from both ends: ten pages of fluent prose and a five-bullet executive summary now cost almost nothing. When your day is still capped at twenty-four hours ([All the Attention in the World](/blog/all-the-attention-in-the-world/)), the hard problem is making every second of attention go further without letting smooth summaries fool you.

## Book smarts, utility, and the Loudness War

Does generating a clear, accurate explanation count as understanding? To an extent, yes. That is what people have always called "book smarts," and intelligence is multifaceted. Organizing scattered, noisy material into clear structure is genuinely useful, and utility is itself a form of intelligence. At the same time, there is no intrinsic value in being correct in isolation. A flawless derivation or summary only matters when it connects to action, stakes, or insight.

AI compression is genuinely useful, right up to the point where **smoothness feels like clarity even when it throws away the only detail that mattered.**

Music engineering solved this exact distinction decades ago. Audio engineers use two tools that map cleanly onto attention compression: dynamic range compressors and filters.

A dynamic range compressor shrinks the gap between the loudest peaks and the quietest background. Used with taste (a gentle ratio and a slow enough attack that the initial transient survives), compression makes a track punchy and legible in a noisy car. Cranked to brickwall limiting, the famous [Loudness War](https://www.soundonsound.com/techniques/end-loudness-war), it crushes every transient flat. The whole track sits at one uniform, ear-fatiguing volume, and all the structural contrast disappears.

That is what standard AI executive summaries do to technical work. In Shannon's terms, they compress by discarding the high-surprise outliers: the weird edge case, the failing invariant, the one assumption that does not hold. Everything reads smoothly while the signal vanishes.

Audio filters expose the second failure mode. A good filter does not pretend to keep everything; it declares a cutoff and trims unwanted mud or fizz outside its band so the mix breathes. Yet as we modeled in [Synthesis by the Numbers](/by-the-numbers/synthesis/), if you crank a classic four-pole low-pass ladder filter's resonance up to `k = 4`, it stops merely shaping the input signal and starts self-oscillating, singing its own pitch. An over-tuned AI summarizer or sycophantic model does the exact same thing: you think you are listening to reality, when you are actually hearing the filter's own resonance.

Real attention scaling is **Automated Pascal**: spending heavy machine compute upfront to hunt down counterexamples, test claims against external tools, and hand a human only the irreducible transient or a pushable interactive model where you can feel where the system breaks.

## Checking the energy math

Spending heavy machine compute upfront always triggers the same pushback: a human brain runs on 20 watts, while AI data centers draw gigawatts. That comparison is true per watt and misleading per finished artifact, because it leaves out time, life-support metabolism, and downstream reuse.

Run a rough comparison on building one of the interactive guides in [By the Numbers](/by-the-numbers/). Writing, researching, coding ten browser simulations, and fact-checking one guide by hand takes roughly 100 skilled human hours. A human body burns roughly 2,000 kcal a day (about 97 watts of food metabolism, or ~10 kWh over 100 hours), plus ~5 to 15 kWh of workstation electricity. Put a wider Vaclav Smil boundary around it (an American's average share of total primary energy runs roughly 8.6 to 9.3 kW continuously per [Our World in Data](https://ourworldindata.org/profile/energy/united-states) and the [U.S. EIA](https://www.eia.gov/energyexplained/us-energy-facts/data-and-statistics.php), or about 860 to 930 kWh across 100 hours), keeping in mind that national overhead burns whether you work or nap.

Now price the AI side, including training. Published 2025 measurements put short median prompts around [0.24 Wh](https://arxiv.org/abs/2508.15734) (Google) to [0.3 Wh](https://epoch.ai/gradient-updates/how-much-energy-does-chatgpt-use) (Epoch AI, for 500 output tokens), rising toward tens of watt-hours on long inputs. Drafting and running four verification subagents on one guide uses roughly 1 to 2 million total tokens; at ~0.5 to 1.5 Wh per 1,000 tokens across long-context and reasoning turns, that is about 0.5 to 3 kWh of inference electricity.

Add amortized training energy. [Meta's Llama 3.1 405B](https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/MODEL_CARD.md) took 30.84 million H100 GPU-hours (~22 GWh GPU-only, or ~30 GWh with server and cooling overhead), and larger frontier runs likely sit in the 25 to 50 GWh range. Amortized across 50 to 100 trillion lifetime tokens, 1 to 2 million tokens carries ~0.3 to 2 kWh (or ~5 to 10 kWh if a 50 GWh model serves only 10 trillion tokens). Total datacenter electricity: roughly **1 to 5 kWh** (about 3 to 13 kWh in primary-energy equivalent, or ~10 to 30 kWh primary under pessimistic assumptions).

Then count the payoff in the resource that is actually scarce: human attention. If 1,000 curious people use that compressed interactive guide and each saves 30 minutes of slogging through scattered papers and dead links, that returns 500 human hours (and ~50 kWh of food metabolism) against a few kilowatt-hours of electricity, plus the hours I still spend steering and verifying. Good compression does not shrink national power draw by 4,600 kWh; the grid keeps humming either way. What it buys is hundreds of human hours returned for harder thinking at a marginal compute cost of a few kilowatt-hours.

## Five imperfect filters for convincing noise

Even with that energy math, Automated Pascal leaves one hard problem: when machines can generate endless plausible explanations, how do you tell genuine discovery from extraordinarily convincing intellectual noise?

There is no single silver bullet. In practice, separating signal from noise takes a mixture of five different filters at different times, because every single one has a blind spot:

1. **Out-of-sample prediction.** Convincing noise explains the past effortlessly. Genuine discovery sticks its neck out on something you have not measured yet and survives contact with the experiment.
2. **Unexpected unification.** Noise piles on jargon and special cases. Genuine discovery compresses complexity across other unrelated problems at the same time.
3. **Hostile survival.** Hand a claim to an adversary rewarded for breaking it with counterexamples. The catch is that survival only proves as much as the test environment: surviving a drug simulation that an LLM assures you is totally fine tells you nothing about human biology.
4. **Skin in the game, tempered by disinterested echoes.** Noise is cheap to publish and scary to bet on. The catch is that conviction and stated confidence are not accuracy. As I traced in [Confidence Is Not a Signal](/blog/confidence-is-not-a-signal/), both eyewitnesses and models sound most certain right when they are wrong, and even insiders with real money on the table overbet bad hands or talk their own book.

   One counterweight is waiting for parties with less commercial self-interest to echo the same claim: if an AI lab sounds an alarm about cryptography, you stay guarded; if independent university researchers start forming working groups, your ears open. Yet that carries its own paradox: the people with the most skin in the game are often the only ones inside the briefing room, while the rest of us are outside reading tea leaves.
5. **Downstream fertility.** Noise gets a polite nod and goes nowhere. Genuine discovery becomes a load-bearing brick that other people's tools, proofs, and systems break without. You rarely see this on day one, which makes time the slowest and cleanest filter of all.

Different kinds of truth require different mixtures of those five. When you are outside the briefing room and half the cards are face down, you do not need certainty to act; you think in asymmetric bets. Take cheap hedges with big downside protection early (like turning on hybrid post-quantum TLS), wait for disinterested corroboration before betting the company, and remember that a good bet can still lose a single hand. Treating any single filter as infallible is how convincing noise sneaks through.

## What I am still figuring out

**Whether useful zero-stakes explanations help or quietly dull us.** If an LLM hands me a crystal-clear explanation that sharpens my own mental model of a system, does it matter whether the model truly understands it? Or does leaning on explanations from an entity with zero stakes slowly train me to accept smooth plausibility in place of hard-won truth? I genuinely do not know yet.

**How to audit my own compressors.** Whenever a workflow compresses 10,000 lines of output down to five findings, I am trusting the filter's taste on what counted as a transient versus mud. I still need a disciplined habit of pulling raw, uncompressed samples at random so I notice when the filter starts singing its own pitch.

**Where the energy surplus actually goes.** Saving 500 hours of human confusion only pays off if people spend those hours thinking harder rather than generating ten times more noise for someone else to summarize.

---

Pascal's apology worked because compression used to prove someone spent real care on your behalf. In a world of free summaries, care looks different: preserving the sharp transients instead of brickwall-limiting them, running the real numbers, and putting every polished claim through more than one filter before trusting your precious twenty-four hours to it.
