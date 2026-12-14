---
layout: post
title: "Catching Up to Riemann"
seo_title: "Catching Up to Riemann: AI Formal Proofs & Comprehension"
date: 2026-12-09
category: "architecture"
description: "A formal proof can be checked long before I can follow it. What should I still learn to do by hand?"
series: "second-place"
tags: [comprehension, agents, attention, architecture]
image:
  path: /assets/images/og/blog-catching-up-to-riemann.png
  width: 1200
  height: 630
  alt: "Catching Up to Riemann"
related_guides:
  - slug: riemann
    title: "Riemann by the Numbers"
    prompt: "Compute zeta zeros, rebuild the prime staircase, and inspect proof size versus verification time."
  - slug: p-vs-np
    title: "P vs NP by the Numbers"
    prompt: "Test the gap between fast verification and hard search that machine-checked proofs exploit."
---

There is a contradiction running down the middle of this site. [By the Numbers](/by-the-numbers/) tries to make complex systems legible to a curious human; the *Second Place* essays (starting with [The Supervisor Was Supposed to Be Smarter](/blog/the-supervisor-was-supposed-to-be-smarter/) and [What We Called Pattern Matching](/blog/what-we-called-pattern-matching/)) accept that machines are already outrunning human comprehension on checkable problems.

I do not want to smooth that tension out. It is the actual subject: what does it mean to stay technically competent, curious, and awake when technical output becomes abundant?

## What an abstraction can promise

Machine code turned into assembly. Assembly turned into C. C turned into Python. Every time the abstraction climbed, the generation closer to the metal worried the next generation would never really understand computers. Expertise did not vanish; it moved up a floor. Raw source code is starting to look very little different from assembly.

The analogy breaks where intent comes in. A compiler targets the semantics of a language, subject to bugs and the boundaries of its specification. An agent interpreting my request has to infer which behavior I meant to preserve. I need to decide how to check its interpretation before I can decide how much of the implementation to read.

## The gym, and the risk of cognitive surrender

Nobody walks into a gym, watches a forklift lift a barbell a hundred times cleaner than they can, and celebrates that they no longer have to lift. If the goal is moving pallets across a warehouse, use the forklift; that is bad friction. If the goal is keeping your muscles from atrophying, outsourcing the resistance defeats the point; that is good friction.

Higher abstractions do not make all practice obsolete; they change which reps are warehouse pallets and which are barbells. Nobody needs to hand-assemble boilerplate anymore, just as nobody hauls freight by hand for fitness.

For almost all of human history, physical fitness was involuntary. You walked, lifted, hauled, and ran because daily survival forced you to. Then cars, elevators, and machines removed the need to practice physical strength. People did not stop developing strength and endurance; they built gyms, laced up running shoes, and started doing it intentionally. And just as obviously, not everyone did. Once movement became optional, society split between people who chose friction on purpose and people who surrendered to convenience.

That is how human expertise works once machines remove the need to practice. People will develop it the same way they run and exercise now: intentionally, and probably not everyone will.

Cognitive exercise is even harder to sustain than physical exercise. Running gives you visible feedback in energy, health, and race times. Taking the slow, manual path on a hard technical problem for an abstract future payoff goes straight against human nature, and it is especially brutal for recent computer science graduates entering a job market where peers using agents move far faster.

My real concern is **cognitive surrender**: mistaking the barbell for a warehouse pallet, and quietly letting your own judgment, skepticism, and curiosity atrophy because an agent on your desk makes thinking feel optional.

## Three tiers, not two

The mistake is treating human understanding as all-or-nothing, either auditing every line yourself or giving up completely. In practice, there are three distinct relationships you can have with a complex system:

1. **Operating the black box.** You treat the internals as a [bonded](/blog/bonded-experts/) box wrapped in safety checks and reversibility, the way an MRI technician operates a superconducting scanner within a strict safety envelope or a driver uses a modern car. For commodities, this is sane and necessary. If it becomes your only mode, it slides into cognitive surrender.
2. **Knowing the shape of the system.** This is the middle ground, and it allows some blindness while still doing real operational work. You do not need to verify every lemma of a proof or read a million lines of Postgres C code to feel how a system behaves, push an interactive model until it bends, and appreciate why its math is elegant. Practically, tier two is what lets you supervise tier one: you can tell when a bonded box has drifted outside its operating envelope because you recognize the shape and scaling laws of the system underneath. That is where [By the Numbers](/by-the-numbers/) lives.
3. **Pushing the boundary.** Here, almost zero blindness is allowed. If you want to break through a frontier, whether that is a new theorem, a database merge engine that survives real Postgres kernel traps, or a piece of music that genuinely surprises an ear, you have to see the whole seam and stay inside the friction.

Knowing which tier you are in for any given problem keeps you grounded. Nobody needs tier-three mastery of everything, yet everyone needs a few domains where they still lift the barbell themselves and a habit of visiting tier two so the world never turns completely opaque.

## Catching up to Riemann

In November 1859, Bernhard Riemann presented [six handwritten manuscript pages](https://www.claymath.org/collections/riemanns-1859-manuscript/) (ten printed pages in the Berlin Academy's *Monatsberichte*) on the distribution of prime numbers, a paper I traced in [Riemann by the Numbers](/by-the-numbers/riemann/).

Almost nobody alive in 1859 could keep up with Riemann in real time. The same was true of Newton, Galois, and Ramanujan. Mathematicians did not look at Riemann and decide that if he was too smart to follow immediately, they should close their eyes and stop studying primes. They spent the next 167 years unpacking those six pages, building visualizations, writing textbooks, and turning flashes of isolated genius into ideas an undergraduate can now grasp in a semester.

On November 20, 2026, Levent Alpöge released a Lean proof of the Riemann Hypothesis produced with Claude. [The original archive had 17.37 million lines, 15.53 million of them code](https://math.mit.edu/~drew/shortgrh/). Even a later compact rewrite took 76,149 lines of code. The [Lean community](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) checked both the statement and the proof. A reader can now follow a [roadmap through the argument](https://rh-lean-roadmap.github.io/rh-lean-roadmap/paper/roadmap.pdf).

The six pages and the seventeen million lines make a beautiful pair of numbers. They’re also wildly different units. A handwritten research paper can leave an enormous amount of work to the reader. A formal proof has to give that work to the checker. The part I care about is the distance between a check that finishes today and an explanation I can understand.

The real difference today is velocity: Riemann's six pages held still while humanity caught up, and AI does not stop publishing while anyone reads. Nobody is going to clear that backlog, and nobody has to. Most mathematics papers published in 1859 were never caught up to either; time and the community singled out Riemann because hundreds of other theorems, tools, and conjectures depended on what he wrote. The same triage applies now: choose which machine discoveries deserve decades of human unpacking by watching which ones become load-bearing for other real work. Humanity has always lived with minds that outran immediate comprehension, and spending a lifetime catching up to the parts that matter is simply curiosity doing its job.

## What I want to keep practicing

**Where tier-three work lives when frontiers outgrow one brain.** If pushing a boundary allows almost zero blindness, what happens when a frontier becomes genuinely too large for any single human mind to hold at once? I suspect tier three becomes a deliberate human-AI duet where the person chooses which ugly seam to stare at without blinking, while the machine holds the surrounding scaffolding.

**Which barbells I refuse to give up.** Every month, another task I used to do by hand gets faster to delegate. Picking which hard cognitive reps I intentionally keep for myself, not because I am faster than the model, but because I do not want to lose the muscle, is becoming a weekly discipline.

**Whether most people will choose the gym.** Physical fitness became optional a century ago, and the results are mixed at best. Cognitive convenience is far more seductive than an elevator. I do not know what a culture looks like if cognitive exercise becomes a minority hobby.

---

I want to be able to use a result I can’t derive and still be curious about why it works. [Try adding a few zeros of the zeta function](/by-the-numbers/riemann/). Watch the prime staircase take shape. That’s an hour I’d happily keep for myself.
