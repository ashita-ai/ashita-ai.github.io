---
layout: post
title: "What We Called Pattern Matching"
date: 2026-12-05
category: "architecture"
description: "Brains are pattern-detection machines that organize noise into something actionable or insightful. Large language models are pattern machines too, with real structural limits. Wherever answers can be checked, individual humans are already in second place, and the checkable territory keeps growing."
series: "second-place"
tags: [agents, comprehension, evals, architecture]
---

Two years ago, working with coding agents felt like babysitting a fast, forgetful contractor. I hand-wrote memory files so they would remember what we had already tried. I hand-wrote crash-recovery files so a dropped session would not erase an afternoon. I curated every block of context, kept a dozen terminal windows open at once, fought hallucinations on almost every run, and hand-held models through work I could finish nearly as fast myself.

Over those two years, the scaffolding peeled off layer by layer. Hallucinations dropped. Independence grew. The hand-holding shrank from line-by-line steering to high-level specs, and then the models crossed an uncomfortable line: they started writing complex software faster than I can.

Then came the last few weeks. Machine-checked mathematics outran human reading speed and government advisories put encryption on an AI-accelerated clock, as I wrote in [The Supervisor Was Supposed to Be Smarter](/blog/the-supervisor-was-supposed-to-be-smarter/).

That forced a question I used to treat as late-night philosophy and now treat as an operational fact. What is intelligence, how much of it is pattern recognition, and is any individual human still the smartest problem-solver in the room?

Looking as fairly as I can at what these models do well and where they still fail, I think the answer is already clear on a large and growing share of cognitive work. On general problem-solving wherever answers can be checked, individual human minds are already in second place, and the checkable territory keeps expanding.

## What intelligence actually does

Arguments about machine intelligence go in circles because people quietly use "intelligence" as a synonym for "human." If the test is whether a system feels like a primate with a childhood and a nervous system, silicon loses by definition. That tells you nothing about how well it thinks.

A cleaner place to start is what brains actually do. A brain is a pattern-detection machine. It takes messy, noisy information and organizes it into something actionable or insightful: a structure that compresses randomness into a rule, explains a piece of the universe, or lets you make a better move next.

That covers far more than textbook logic. Poker is intelligent: you cannot see the other cards, so you weigh probabilities, track hidden likelihoods, and revise your bets as imperfect evidence arrives (a problem we broke down in [Game Theory by the Numbers](/by-the-numbers/game-theory/)).

Music is intelligent too. Pure repetition is boring and pure randomness is noise. Good music walks the narrow ridge between them, making connections that are not obvious in advance and yet feel completely coherent the moment they land. Mathematics and engineering live on that same ridge. Finding non-obvious, coherent structure is most of the job.

Psychology and AI research split that job along a useful line. In 1963, [Raymond Cattell](https://doi.org/10.1037/h0046743) separated crystallized intelligence (accumulated knowledge and learned playbooks) from fluid intelligence (reasoning through unfamiliar problems without one). In 2019, François Chollet sharpened the distinction in [*On the Measure of Intelligence*](https://arxiv.org/abs/1911.01547), defining intelligence as "skill-acquisition efficiency over a scope of tasks" rather than memorized static skill.

That split matters because it exposes a tension that most AI debates gloss over: **learning efficiency** (how cheaply a mind acquires a new skill) and **problem-solving ceiling** (what a mind can actually organize and solve once built) are two different axes. A system can lose badly on the first and still beat you on the second.

## Pattern recognition all the way down

The laziest dismissal of large language models is that they are "just pattern matching." That dismissal proves too much about us.

Decades of cognitive science show that human expertise itself runs largely on pattern recognition. In 1973, [William Chase and Herbert Simon](https://doi.org/10.1016/0010-0285%2873%2990004-2) showed chess masters and beginners mid-game boards for five seconds. Masters reconstructed almost the entire position from memory, until the researchers scrambled the exact same pieces randomly onto the board, at which point master recall collapsed to a beginner's. [Simon and Gilmartin](https://doi.org/10.1016/0010-0285%2873%2990024-8) estimated that chess mastery rests on roughly 50,000 stored perceptual chunks.

In their 2009 paper [*Conditions for Intuitive Expertise*](https://doi.org/10.1037/a0016755), Daniel Kahneman and Gary Klein endorsed Simon's blunt summary: "Intuition is nothing more and nothing less than recognition." When an environment has stable regularities and rapid feedback (firefighting, medicine, chess, production debugging), fast recognition is genuine expertise. Even sensory neuroscience models the cortex through [predictive coding](https://doi.org/10.1017/S0140525X12000477), a hierarchy of predictions constantly updated against error.

Organizing raw noise into compressed, reusable structure (the equivalence between prediction and compression we traced in [Information by the Numbers](/by-the-numbers/information/) and tested empirically in [Delétang et al., 2024](https://arxiv.org/abs/2309.10668)) is how any mind builds leverage over the world.

Interpretability work confirms that next-token prediction in transformers builds real internal structure rather than memorizing surface strings. [Othello-GPT](https://arxiv.org/abs/2210.13382), trained solely on raw move lists with no rules, built an internal map of the 64-square board where editing a single square causally updated the model's legal move predictions; [follow-up work](https://arxiv.org/abs/2309.00941) showed that representation is linear in relative player coordinates and steerable with simple vector arithmetic. In March 2025, Anthropic's [*On the Biology of a Large Language Model*](https://transformer-circuits.pub/2025/attribution-graphs/biology.html) traced circuits inside Claude planning ahead before writing a rhyming couplet, picking candidate end-words at the newline and steering the whole sentence to land on them.

That refutes the claim that LLMs are mere lookup tables. It shows that deep pattern recognition produces genuine intelligence. On its own, though, it does not settle any ranking. To argue where models stand relative to us, you have to look squarely at both their real limits and what they actually solve.

## Incredible recognition machines, genuinely limited minds

Pattern-first language models are still deeply limited minds, and those limits are structural and measurable.

On Chollet's efficiency axis, biology still wins by wide margins. A child acquires fluent language and intuitive physics from roughly [10 million to 100 million words](https://doi.org/10.1016/j.tics.2023.08.007) on a brain drawing about [20 watts](https://doi.org/10.1073/pnas.172399499). Frontier models train on [15 trillion](https://arxiv.org/abs/2407.21783) to [36 trillion tokens](https://arxiv.org/abs/2505.09388), and global AI data center capacity crossed roughly [30 gigawatts](https://epoch.ai/data-insights/ai-datacenter-power) by late 2025, with single campuses now exceeding a gigawatt. If intelligence meant sample efficiency during training, this essay would end right here.

Their competence also has strange geometry. In 2023, a Harvard and BCG study across 758 consultants named it the ["jagged technological frontier"](https://ssrn.com/abstract=4573321): inside the boundary, AI lifted speed and quality sharply; millimeters outside it, people trusting the model did 19 percentage points worse than people working alone. Three years later, the frontier is far wider and still jagged. The same models solving competition mathematics still stumble on open-ended, unverified judgment.

Weights also stay frozen after training. I stopped hand-writing memory files because agent harnesses automated the scratchpad, not because the model started remembering. As David Silver and Richard Sutton argued in [*Welcome to the Era of Experience*](https://storage.googleapis.com/deepmind-media/Era-of-Experience%20/The%20Era%20of%20Experience%20Paper.pdf), a system that resets to static weights every morning cannot consolidate months of lived mistakes into permanent intuition the way a senior engineer does.

Then there is the poker problem: hidden state and causality. Yann LeCun's critique still holds that a house cat navigates 3D physics and physical planning better than any language model. In November 2026, [Balestriero, LeCun, and Varaku](https://arxiv.org/html/2611.24778v1) formalized a deeper version of that gap, showing that world models trained only on passive factual transitions cannot answer counterfactual "what if" questions when hidden variables shift underneath them. [Henry Farrell, Alison Gopnik, and colleagues](https://pubmed.ncbi.nlm.nih.gov/40080578/) put the broader point well in *Science*: much of what feels uncanny in an LLM is a compressed, queryable cultural technology rather than an independent biological agent.

You see all of those gaps collide in messy real-world work, especially where there is no compiler to grade the answer and half the cards stay face down. On CAIS and Scale's [Remote Labor Index](https://www.remotelabor.ai/), which grades complete freelance deliverables across software, design, architecture, and analysis, frontier agents jumped from [2.5%](https://scale.com/blog/rli) in October 2025 to 41.25% by November 2026. That climb is rapid, and it still leaves nearly 59% of messy projects below a human professional, before you count organizational politics, taste, or legal accountability.

Today's models are jagged, power-hungry, amnesiac across sessions, disembodied, and worse than a toddler at loading a dishwasher ([Moravec's paradox](https://en.wikipedia.org/wiki/Moravec%27s_paradox) is alive and well). Those concessions are real. They also trace the exact boundary of where humans still hold the lead: efficiency, embodiment, continual lived memory, and unverified judgment.

## Why second place does not wait for human-like

Proving that a machine is not human, or that it trains inefficiently, does not settle who solves the harder problem when it lands on the desk.

In a 1984 keynote ([EWD898](https://www.cs.utexas.edu/~EWD/transcriptions/EWD08xx/EWD898.html)), Edsger Dijkstra wrote that asking whether machines can think is "about as relevant as the question of whether Submarines Can Swim." The point is not that raw speed equals intelligence. The point is that different machinery and different failure modes do not disqualify a capability from counting as the real thing.

What changed between 2024 and late 2026 is that labs stopped treating single-pass pattern matching as the whole engine. Back in 2016, [AlphaGo](https://doi.org/10.1038/nature16961) showed what happens when neural pattern recognition prunes an impossible search space so test-time search can explore the promising branches. Over the last two years, the industry generalized that loop to language, code, and mathematics: learned priors proposing hypotheses, reinforcement learning teaching models to backtrack and check themselves ([DeepSeek-R1](https://doi.org/10.1038/s41586-025-09422-z)), and objective verifiers (compilers, unit tests, proof assistants like Lean) grading each step.

Skeptics sometimes object that relying on a verifier does not count. Humans rely on external verifiers too: chalkboards, compilers, lab experiments, peer review. We do not dock a mathematician's intelligence for running Lean. The difference is what happens when you hand both of us the same checker. Wherever coherence can be checked objectively, models are no longer just remixing past human work. They are finding genuinely novel moves on the ridge between repetition and noise.

If you rank minds by what they can actually organize and solve at inference time across unrelated domains (breadth of domains, depth on novel problems, and speed of search), the last eighteen months moved the standings decisively wherever answers can be checked.

In May 2025, Google DeepMind's [AlphaEvolve](https://arxiv.org/abs/2506.13131) paired Gemini with evolutionary search and automated evaluators to find a 48-multiplication algorithm for 4x4 complex matrices, beating Volker Strassen's 1969 record of 49 for the first time in 56 years. Across more than 50 open math and algorithmic benchmarks, it surpassed the best known human constructions on roughly a fifth of them. You cannot copy a 56-year-old record breaker out of training data.

In mathematics, AI moved at the International Mathematical Olympiad from a [28/42 silver medal](https://deepmind.google/discover/blog/ai-solves-imo-problems-at-silver-medal-level/) with manual formalization in 2024, to an official [35/42 gold-medal standard](https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/) in natural language in 2025, to verified 42/42 scores in 2026. On Epoch AI's private [FrontierMath Tier 4](https://epoch.ai/benchmarks/frontiermath-tier-4-v2) research problems, frontier models went from single digits to near-saturation this year.

Even fluid rule discovery at inference time moved faster than almost anyone expected. When [ARC-AGI-3](https://arxiv.org/abs/2603.24621) launched in March 2026 with 135 zero-instruction interactive environments (and hundreds of levels) built specifically to defeat memorized skill, humans solved 100% and frontier AI scored below 1%. Roughly eight months later, ARC Prize co-founder Mike Knoop [reported](https://arcprize.org/blog/arc-prize-2026-results-analysis) that three frontier models had reached near-perfect scores across ARC-AGI-1, 2, and 3 by building explicit symbolic models in context. Under strict Kaggle compute limits, top action-efficiency scores hit 72.56% and the $700,000 grand prize remained unclaimed. Both halves of that result matter: Chollet's efficiency critique still holds, and the claim that these systems cannot adapt to unfamiliar rules at inference time does not.

In software, [METR](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) tracks the length of engineering tasks (in skilled human hours) that models complete at a 50% success rate. That horizon has doubled roughly every 3.6 months, reaching around 40 human hours in November 2026 across its pooled benchmark suites (and up to 27 hours on its newer verifiable tasks alone), even while METR noted that models still appear to have worse judgment than human experts on hard-to-verify work.

Then add the operational asymmetries. Human attention is serial, slow to read, impossible to copy, and foggy after dinner. A frontier system can ingest an entire repository in seconds, pull from every published field at once, branch into a hundred parallel hypotheses, check each one against a compiler or proof assistant, and run at three in the morning without losing focus. Problem-solving in the real world is not graded per watt or per training token. It is graded by what you can organize, verify, and solve when it counts.

There is an old name for the habit of waving this away. People usually quote Larry Tesler's Theorem (from Douglas Hofstadter's *Gödel, Escher, Bach*) as "AI is whatever hasn't been done yet." On his own site, [Tesler clarified](https://www.nomodes.com/larry-tesler-consulting/adages-and-coinages) what he actually said around 1970: "Intelligence is whatever machines haven't done yet."

To be fair, Tesler's Theorem cuts both ways, and some earlier dismissals were right. Deep Blue beat Kasparov in 1997 with a narrow chess search engine that could not generalize to checkers, let alone biology or software. AlphaFold solved protein folding in 2020 without becoming a general reasoner. Calling those systems narrow tools rather than general intelligence was accurate, not moving the goalposts.

What changed this year is generality. This is no longer a chess engine or a single-purpose biology tool. One general substrate now matches or beats domain specialists across research math, algorithm design, zero-instruction rule induction, and multi-day software engineering, while pulling across every published discipline at once.

Notice what happens when you compare one general model to any individual human mind rather than to a composite of all humanity (Terence Tao's math, a staff engineer's code, a great musician's taste, and a toddler's hands) or to a human already armed with AI tools. No individual person has all of those skills. On general problem-solving wherever answers can be checked, any individual human is already in second place. And the checkable territory keeps growing: every time we turn a messy craft into a simulator, a test suite, or a formal spec, another slice of work crosses the line.

## What I am still figuring out

**Where taste and unverified coherence actually live.** Models already find non-obvious, coherent leaps wherever a formal verifier exists. In music, product design, and software architecture, coherence is felt by people long before anyone can write a test suite for it, and the poker cards stay face down. I do not know whether that gap is a lasting human edge or just the next domain waiting for better feedback loops.

**How long frozen weights stay a real barrier.** The lack of continual, lived learning across months still makes agents feel oddly thin compared to a senior colleague who remembers why a bad migration hurt three years ago. Watching ARC-AGI-3 go from under 1% to near-perfect in eight months cured me of assuming an architectural gap will stay open for five years.

**How to stay sharp from second place.** In [The Supervisor Was Supposed to Be Smarter](/blog/the-supervisor-was-supposed-to-be-smarter/), I focused on the engineering problem of operating systems you can no longer out-think: blast radius, reversibility, and executable harnesses. There is a harder personal question underneath it. How do you keep building real judgment, curiosity, and taste when the tool on your desk already writes complex software and proofs faster than you can?

---

Two years ago, managing twelve terminal windows and hand-writing crash-recovery files made it easy to call these models "just pattern matching." The scaffolding proved who was really doing the thinking.

The scaffolding is mostly gone now. Brains were pattern-detection machines all along, turning noise into bets, proofs, and music. We built a different kind of pattern machine, louder, hungrier, jagged, still clumsy at things a cat does without trying, and wired it to search and verification. You can keep a strict definition of intelligence and still argue, fairly, that humans hold first place on efficiency, embodiment, and unverified judgment. On general problem-solving wherever answers can be checked, the standings have already flipped, and that border is moving one way.
