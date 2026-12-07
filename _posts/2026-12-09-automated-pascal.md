---
layout: post
title: "Automated Pascal"
date: 2026-12-09
category: "architecture"
description: "In 1656, Blaise Pascal apologized for writing a long letter because he lacked the leisure to make it shorter. Automated Pascal means spending heavy machine compute upfront to do that hard compression work for us, keeping every sharp edge intact instead of smoothing it flat."
series: "second-place"
tags: [attention, comprehension, agents, evals]
---

On December 4, 1656, near the close of his sixteenth [*Provincial Letter*](https://fr.wikisource.org/wiki/Les_Provinciales_%28Vall%C3%A9e%29/16), Blaise Pascal apologized to his readers: "I have made this longer only because I did not have the leisure to make it shorter."

Pascal was writing public arguments for busy Parisians, not academic treatises. Dumping every citation and tangent onto the page was fast; it shifted the sorting burden onto the reader. Cutting an argument down to its load-bearing core without dulling its edge required extra hours upfront. For 370 years, brevity functioned as a rough proof that someone spent real care on your behalf.

Large language models broke that signal from both ends. Ten pages of fluent prose and a five-bullet executive summary now cost almost nothing. Meanwhile, as I argued in [The Supervisor Was Supposed to Be Smarter](/blog/the-supervisor-was-supposed-to-be-smarter/) and [Bonded Experts](/blog/bonded-experts/), machines are generating code, proofs, and analysis faster than any person can read, while human attention stays capped at twenty-four hours a day ([All the Attention in the World](/blog/all-the-attention-in-the-world/)).

That is where the idea of **Automated Pascal** comes from. Instead of slapping a cheap summary on top of a pile of machine output, Automated Pascal means spending heavy machine compute upfront to do the hard, slow editing Pascal lacked the leisure for: running claims against external tools, hunting down the one edge case that breaks, discarding everything that passed cleanly, and handing a human the shortest honest artifact that still preserves every sharp edge.

## Smooth summaries vs. sharp transients

Part of why this distinction gets blurred is that generating a clear, accurate explanation does count as understanding to an extent. People have always called that "book smarts," and organizing scattered noise into clean structure is genuinely useful (as I explored in [What We Called Pattern Matching](/blog/what-we-called-pattern-matching/)). At the same time, there is no intrinsic value in being correct in isolation. A tidy summary only helps when it preserves the details that change your decision.

AI compression is genuinely useful right up to the point where **smoothness feels like clarity even when it throws away the only detail that mattered.**

Music engineering solved this exact distinction decades ago with two tools that map cleanly onto attention: dynamic range compressors and filters.

A dynamic range compressor narrows the gap between the loudest peaks and the quietest background. Used with taste (a gentle ratio and a slow enough attack that the initial transient survives), it makes a track punchy and clear in a noisy car. Cranked to brickwall limiting, the famous [Loudness War](https://www.soundonsound.com/techniques/end-loudness-war), it crushes every transient flat. The whole track sits at one uniform, ear-fatiguing volume, and all structural contrast disappears.

Standard AI executive summaries are brickwall limiters for technical work. They compress by discarding the high-surprise outliers: the weird edge case, the failing invariant, the one assumption that does not hold. Everything reads smoothly while the signal vanishes.

Audio filters expose the second failure mode. A good filter does not pretend to keep everything; it declares a cutoff and trims mud or fizz outside its band so the mix breathes. Yet as we modeled in [Synthesis by the Numbers](/by-the-numbers/synthesis/), if you crank a classic four-pole low-pass ladder filter's resonance up to `k = 4`, it stops merely shaping the input signal and starts self-oscillating, singing its own pitch. An over-tuned summarizer or sycophantic model does the same thing: you think you are listening to reality, when you are actually hearing the filter's own resonance.

Real attention scaling keeps the transients intact. Instead of giving you five soothing bullets, an Automated Pascal workflow runs adversarial checks before you ever look, surfacing only the counterexample that cracked or handing you a pushable model (like the browser tools in [By the Numbers](/by-the-numbers/)) where you can feel where a system bends.

## What the compute trade actually buys

Spending heavy machine compute upfront always draws the same pushback: a human brain runs on 20 watts, while AI data centers draw gigawatts. That comparison is true per watt and misleading per finished artifact, because it leaves out time and reuse.

Take building one interactive guide in [By the Numbers](/by-the-numbers/). Researching, writing, coding ten browser simulations, and fact-checking one guide by hand takes roughly 100 skilled human hours (about 10 kWh of food metabolism at 2,000 kcal a day plus ~5 to 15 kWh of workstation electricity). Drafting and running four verification subagents on one guide burns roughly 1 to 2 million total tokens: about 0.5 to 3 kWh of inference electricity based on 2025 benchmarks ([Google](https://arxiv.org/abs/2508.15734), [Epoch AI](https://epoch.ai/gradient-updates/how-much-energy-does-chatgpt-use)), plus roughly 0.3 to 2 kWh of amortized training energy anchored to [Meta's Llama 3.1 405B](https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/MODEL_CARD.md) scale across tens of trillions of lifetime tokens. Total datacenter electricity lands around **1 to 5 kWh** (roughly 3 to 13 kWh in primary-energy equivalent, plus the hours I still spend steering and verifying).

Now count the payoff in the resource that is actually scarce: human attention. If 1,000 readers use that compressed guide and each saves 30 minutes of digging through scattered papers and dead links, that returns 500 human hours at a marginal compute cost of a few kilowatt-hours. Good compression does not shrink national grid load; the grid keeps humming either way. It trades cheap electricity for hundreds of hours of scarce human focus.

## Telling real compression from convincing noise

Even when the compute trade makes sense, Automated Pascal leaves one hard problem: when machines can produce endless polished explanations, how do you tell genuine discovery from extraordinarily convincing noise?

No single test works everywhere, because every filter has a blind spot. In practice, separating signal from noise takes a mixture of five imperfect checks:

1. **Risky predictions.** Convincing noise explains the past effortlessly. Genuine insight sticks its neck out on something you have not measured yet and survives contact with the experiment.
2. **Simplifying other problems.** Noise piles on jargon and special cases. Real compression makes other, unrelated problems simpler at the same time.
3. **Surviving hostile tests against reality.** Hand a claim to an adversary rewarded for breaking it with counterexamples. The catch is that survival only proves as much as the test environment: surviving a drug simulation that an LLM assures you is totally fine tells you nothing about human biology.
4. **Stakes, tempered by independent echoes.** Noise is cheap to publish and expensive to underwrite, which is why [bonded experts](/blog/bonded-experts/) matter. Still, conviction is not accuracy: as I traced in [Confidence Is Not a Signal](/blog/confidence-is-not-a-signal/), both eyewitnesses and models sound most certain right when they are wrong, and insiders with real money on the table still overbet bad hands or talk their own book. Waiting for parties with less commercial self-interest to echo a claim helps (if an AI lab warns about cryptography, you stay guarded; if university researchers start forming working groups, your ears open). Yet that carries its own trap, as we saw with [Post-AI Encryption](/blog/post-ai-encryption/): the people with the most skin in the game are often the only ones inside the briefing room, while everyone else is outside reading tea leaves.
5. **Whether anything else builds on it.** Noise gets a polite nod and goes nowhere. Genuine discovery becomes a load-bearing brick that other people's tools, proofs, and systems break without. You rarely know that on day one, which makes time the slowest and cleanest filter of all.

When you are outside the briefing room and half the cards are face down, you do not wait for certainty; you think in asymmetric bets. Take cheap hedges with big downside protection early (like turning on hybrid post-quantum TLS), wait for independent corroboration before betting the company, and remember that a good bet can still lose a single hand.

## What I am still figuring out

**Whether useful zero-stakes explanations help or quietly dull us.** If an LLM hands me a crystal-clear explanation that sharpens my own mental model of a system, does it matter whether the model truly understands it? Or does leaning on explanations from an entity with zero stakes slowly train me to accept smooth plausibility in place of hard-won truth? I genuinely do not know yet.

**How to audit my own compressors.** Whenever an Automated Pascal workflow shrinks 10,000 lines of output down to five findings, I am trusting the filter's taste on what counted as a transient versus mud. I still need a disciplined habit of pulling raw, uncompressed samples at random so I catch the moment the filter starts singing its own pitch.

**Where the saved hours actually go.** Returning 500 hours of human attention only pays off if people spend those hours thinking harder rather than generating ten times more noise for someone else to compress.

---

Pascal's apology worked because making something short used to prove someone spent real care on your behalf. Automated Pascal tries to rebuild that bargain with machine compute: preserve the sharp transients instead of brickwall-limiting them, trade cheap electricity for scarce human attention, and run every polished claim through more than one filter before trusting your twenty-four hours to it.
