---
layout: post
title: "What We Called Pattern Matching"
seo_title: "What We Called Pattern Matching: AI Verification Limits"
date: 2026-12-05
category: "architecture"
description: "Both brains and LLMs are pattern machines. Wherever answers can be checked, humans are already in second place, and the checkable territory keeps growing."
series: "second-place"
tags: [agents, comprehension, evals, architecture]
image:
  path: /assets/images/og/blog-what-we-called-pattern-matching.png
  width: 1200
  height: 630
  alt: "What We Called Pattern Matching"
related_guides:
  - slug: p-vs-np
    title: "P vs NP by the Numbers"
    prompt: "Compare checking a proposed solution against finding one across packing and SAT problems."
  - slug: information
    title: "Information by the Numbers"
    prompt: "Compare compressibility, cross-entropy, and perplexity to see what pattern models optimize."
---

Two years ago, working with coding agents felt like babysitting a fast, forgetful contractor. I hand-wrote memory files so they would remember what we had tried, hand-wrote crash-recovery files so a dropped session would not erase an afternoon, kept a dozen terminal windows open, and hand-held models through work I could finish nearly as fast myself.

Over those two years, the scaffolding peeled off. Hallucinations dropped, independence grew, and the models crossed an uncomfortable line: they started writing complex software faster than I can. Then came the last few weeks, when machine-checked mathematics outran human reading speed and government advisories put encryption on an AI-accelerated clock ([The Supervisor Was Supposed to Be Smarter](/blog/the-supervisor-was-supposed-to-be-smarter/)).

Looking as fairly as I can at what these models do well and where they still fail, I think the answer to the obvious question is already here. On general problem-solving wherever answers can be checked, individual human minds are already in second place, and the checkable territory keeps expanding.

## What intelligence actually does

Arguments about machine intelligence go in circles because people quietly treat "intelligence" as a synonym for "human." Start instead with what brains actually do. A brain is a pattern-detection machine: it takes noisy information and organizes it into something actionable or insightful, a structure that compresses randomness into a rule or lets you make a better move next.

That covers far more than textbook logic. Poker is intelligent: you cannot see the other cards, so you weigh probabilities, track hidden likelihoods, and revise your bets as imperfect evidence arrives (a problem I broke down in [Game Theory by the Numbers](/by-the-numbers/game-theory/)). Music is intelligent too: pure repetition is boring, pure randomness is noise, and good music walks the narrow ridge between them, making connections that are not obvious in advance and yet feel completely coherent the moment they land. Mathematics and engineering live on that same ridge.

Psychology and AI research split that job along a useful line. [Raymond Cattell](https://doi.org/10.1037/h0046743) separated crystallized intelligence (accumulated playbooks) from fluid intelligence (reasoning through unfamiliar problems without one). François Chollet sharpened that split in [*On the Measure of Intelligence*](https://arxiv.org/abs/1911.01547), defining intelligence as "skill-acquisition efficiency over a scope of tasks" rather than memorized static skill. That distinction exposes a tension most AI debates gloss over: **learning efficiency** (how cheaply a mind acquires a new skill) and **problem-solving ceiling** (what a mind can actually solve once built) are two different axes. A system can lose badly on the first and still beat you on the second.

## Pattern recognition all the way down

The laziest dismissal of large language models is that they are "just pattern matching." That dismissal proves too much about us.

In 1973, [William Chase and Herbert Simon](https://doi.org/10.1016/0010-0285%2873%2990004-2) showed chess masters and beginners mid-game boards for five seconds. Masters reconstructed almost the entire position from memory, until the researchers scrambled the exact same pieces randomly onto the board, at which point master recall collapsed to a beginner's. [Simon and Gilmartin](https://doi.org/10.1016/0010-0285%2873%2990024-8) estimated that mastery rests on roughly 50,000 stored perceptual chunks. In their 2009 paper [*Conditions for Intuitive Expertise*](https://doi.org/10.1037/a0016755), Daniel Kahneman and Gary Klein endorsed Simon's blunt summary: "Intuition is nothing more and nothing less than recognition." Compressing noise into reusable structure (the link between prediction and compression I traced in [Information by the Numbers](/by-the-numbers/information/)) is how human expertise builds leverage over the world.

Interpretability work shows that next-token prediction in transformers builds real internal structure too, not surface lookup tables. [Othello-GPT](https://arxiv.org/abs/2210.13382), trained solely on raw move lists with no rules, built an internal map of the 64-square board where editing one internal square causally updated its legal move predictions. In 2025, Anthropic's [*On the Biology of a Large Language Model*](https://transformer-circuits.pub/2025/attribution-graphs/biology.html) traced circuits inside Claude planning ahead before writing a rhyming couplet, picking candidate end-words at the newline and steering the whole sentence to land on them.

That refutes the lookup-table dismissal and shows deep pattern recognition produces genuine intelligence. On its own, though, it does not settle any ranking.

## Incredible recognition machines, genuinely limited minds

Pattern-first language models still have hard, structural limits.

On Chollet's efficiency axis, biology wins by orders of magnitude. A child acquires fluent language and intuitive physics from roughly [10 million to 100 million words](https://doi.org/10.1016/j.tics.2023.08.007) on a brain drawing about [20 watts](https://doi.org/10.1073/pnas.172399499). Frontier models train on [15 trillion](https://arxiv.org/abs/2407.21783) to [36 trillion tokens](https://arxiv.org/abs/2505.09388) inside data centers that crossed [30 gigawatts](https://epoch.ai/data-insights/ai-datacenter-power) globally by late 2025. If intelligence meant sample efficiency during training, this essay would end right here.

Their competence is also strangely uneven, what a Harvard and BCG study of 758 consultants called the ["jagged technological frontier"](https://ssrn.com/abstract=4573321): impressive inside the boundary, suddenly brittle millimeters outside it. And weights stay frozen after training. I stopped hand-writing memory files because agent harnesses automated the scratchpad, not because the model started remembering. As David Silver and Richard Sutton argued in [*Welcome to the Era of Experience*](https://storage.googleapis.com/deepmind-media/Era-of-Experience%20/The%20Era%20of%20Experience%20Paper.pdf), a system resetting to static weights every morning cannot consolidate months of lived mistakes into permanent intuition.

Then there is the poker problem: hidden state, physical reality, and messy unverified work. A house cat still navigates 3D physics better than any language model, and [Balestriero, LeCun, and Varaku (2026)](https://arxiv.org/html/2611.24778v1) showed that passive world models still fail counterfactual "what if" questions when hidden variables shift underneath them. You see all of those limits collide on CAIS and Scale's [Remote Labor Index](https://www.remotelabor.ai/), which grades complete freelance deliverables: frontier agents surged from [2.5%](https://scale.com/blog/rli) in October 2025 to 41.25% by November 2026, yet nearly 59% of messy real-world projects still fall short of a human professional.

Those concessions trace the exact territory where humans still lead: efficiency, embodiment, continual lived memory, and unverified judgment.

## Why second place does not wait for human-like

Proving that a machine is not human, or trains inefficiently, does not settle who solves the harder problem when it lands on the desk. In 1984 ([EWD898](https://www.cs.utexas.edu/~EWD/transcriptions/EWD08xx/EWD898.html)), Edsger Dijkstra wrote that asking whether machines can think is "about as relevant as the question of whether Submarines Can Swim." Different machinery and different failure modes do not disqualify a capability from counting as the real thing.

What changed between 2024 and late 2026 is that labs coupled single-pass pattern recognition to test-time search, reinforcement learning ([DeepSeek-R1](https://doi.org/10.1038/s41586-025-09422-z)), and objective verifiers (compilers, unit tests, proof assistants like Lean), generalizing the [AlphaGo](https://doi.org/10.1038/nature16961) loop to code, math, and science. Skeptics sometimes object that relying on a verifier does not count. Humans rely on chalkboards, compilers, lab experiments, and Lean too; the difference is what happens when you hand both of us the same checker.

Rank minds by what they can organize and solve at inference time across unrelated domains (breadth, depth on novel problems, and speed of search), and the last eighteen months moved the standings decisively wherever answers can be checked:

- In May 2025, DeepMind's [AlphaEvolve](https://arxiv.org/abs/2506.13131) paired Gemini with evolutionary search to find a 48-multiplication algorithm for 4x4 complex matrices, beating Volker Strassen's 1969 record of 49 for the first time in 56 years and surpassing human records on roughly a fifth of over 50 open benchmarks. You cannot copy a 56-year-old record breaker out of training data.
- In mathematics, AI went from a [28/42 silver](https://deepmind.google/discover/blog/ai-solves-imo-problems-at-silver-medal-level/) at the 2024 IMO to an official [35/42 gold](https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/) in 2025 and verified 42/42 scores in 2026, while pushing Epoch AI's private [FrontierMath Tier 4](https://epoch.ai/benchmarks/frontiermath-tier-4-v2) research suite near saturation.
- On Chollet's zero-instruction interactive [ARC-AGI-3](https://arxiv.org/abs/2603.24621) benchmark, frontier AI jumped from below 1% at its March 2026 launch to [near-perfect scores](https://arcprize.org/blog/arc-prize-2026-results-analysis) across ARC-AGI-1, 2, and 3 eight months later by building explicit symbolic models in context (while strict Kaggle compute limits topped out at 72.56%, keeping Chollet's efficiency critique alive even as the adaptability critique fell).
- In software, [METR](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) measured 50%-success engineering horizons doubling roughly every 3.6 months, reaching around 40 human hours across pooled suites in November 2026 (up to 27 hours on its newer verifiable tasks alone), while noting models still show worse judgment than human experts on hard-to-verify work.

Add the operational asymmetry. Human attention is serial, slow to read, impossible to copy, and foggy after dinner. A frontier system reads an entire repository in seconds, draws across every published field at once, branches into a hundred parallel hypotheses, and runs at three in the morning without losing focus.

Some earlier dismissals of AI were fair. Deep Blue really was a narrow chess engine, and AlphaFold really was a single-purpose protein tool; calling them narrow tools rather than general intelligence was accurate, not [Tesler's Theorem](https://www.nomodes.com/larry-tesler-consulting/adages-and-coinages) ("Intelligence is whatever machines haven't done yet"). What changed this year is generality. One substrate now matches or beats specialists across research math, algorithm design, zero-instruction rule induction, and multi-day software engineering at once.

Skeptics still compare that single system against a composite of all humanity (Terence Tao's math, a staff engineer's code, a great musician's taste, and a toddler's hands) or against a human already armed with AI tools. No individual person has all of those skills. On general problem-solving wherever answers can be checked, any individual human is already in second place, and every time we turn another craft into a simulator, test suite, or formal spec, another slice of work crosses the line.

## What I am still figuring out

**Where taste and unverified coherence live.** Models already find non-obvious, coherent leaps wherever a formal verifier exists. In music, product design, and architecture, coherence is felt by people long before anyone can write a test suite for it, and the poker cards stay face down. I do not know whether that gap is a lasting human edge or just harder to score.

**How long frozen weights stay a barrier.** Lacking continual, lived learning across months still makes agents feel strangely thin next to a senior colleague who remembers why a bad migration hurt three years ago. Watching ARC-AGI-3 go from under 1% to near-perfect in eight months cured me of assuming an architectural gap stays open for five years.

**How to stay sharp from second place.** In [The Supervisor Was Supposed to Be Smarter](/blog/the-supervisor-was-supposed-to-be-smarter/), I focused on operating systems you cannot out-think. Underneath sits a harder personal question: how do you keep building judgment, curiosity, and taste when the tool on your desk already writes complex software and proofs faster than you can?

---

Two years ago, managing twelve terminal windows and hand-writing crash-recovery files made it easy to call these models "just pattern matching." The scaffolding proved who was doing the thinking.

The scaffolding is mostly gone now. Brains were pattern-detection machines all along, turning noise into bets, proofs, and music. We built a different kind of pattern machine, louder, hungrier, jagged, still clumsy at things a cat does without trying, and wired it to search and verification. You can keep a strict definition of intelligence and still argue, fairly, that humans hold first place on efficiency, embodiment, and unverified judgment. On general problem-solving wherever answers can be checked, the standings have already flipped, and that border is moving one way.
