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

There is a contradiction running down the middle of this site. [By the Numbers](/by-the-numbers/) tries to make complex systems legible to a curious human, while machines are already outrunning human comprehension on formally checkable problems.

I do not want to smooth that tension out. It is the actual subject: what does it mean to stay technically competent, curious, and awake when technical output becomes abundant?

## What an abstraction can promise

Machine code turned into assembly. Assembly turned into C. C turned into Python. Every time the abstraction climbed, the generation closer to the metal worried the next generation would never really understand computers. Expertise did not vanish; it moved up a floor.

The analogy breaks where intent comes in. A compiler targets the semantics of a language, subject to bugs and the boundaries of its specification. An agent interpreting my request has to infer which behavior I meant to preserve. I need to decide how to check its interpretation before I can decide how much of the implementation to read.

## Intentional friction

For most of human history, physical fitness was involuntary. Cars and machines removed that necessity, so people who wanted to stay strong started exercising on purpose, and plenty of people didn't. Intellectual practice is moving in the same direction, except taking the slow manual path for an abstract future payoff is even harder to sustain (especially for recent graduates entering a job market where peers using agents move far faster).

My concern is quietly letting judgment, skepticism, and curiosity atrophy because an agent makes thinking feel optional. Human understanding does not have to be all-or-nothing:

1. **Operating the black box.** You rely on safety checks and reversibility the way a driver uses a modern car. For commodities, that is sane. As your only mode, it slides into atrophy.
2. **Knowing the shape of the system.** You do not need to verify every lemma of a proof or read a million lines of Postgres C code to feel how a system behaves, push an interactive model until it bends, and tell when something has drifted outside its operating envelope. That is where [By the Numbers](/by-the-numbers/) lives.
3. **Pushing the boundary.** If you want to break through a frontier (a new theorem, a database merge engine that survives real Postgres kernel traps, or a piece of music that genuinely surprises an ear), you have to stay inside the friction.

Nobody needs that third level everywhere, yet everyone needs a few domains where they still do the hard reps themselves and a habit of visiting the second so the world never turns completely opaque.

## Catching up to Riemann

In November 1859, Bernhard Riemann presented [six handwritten manuscript pages](https://www.claymath.org/collections/riemanns-1859-manuscript/) (ten printed pages in the Berlin Academy's *Monatsberichte*) on the distribution of prime numbers, a paper I traced in [Riemann by the Numbers](/by-the-numbers/riemann/).

Almost nobody alive in 1859 could keep up with Riemann in real time. The same was true of Newton, Galois, and Ramanujan. Mathematicians did not look at Riemann and decide that if he was too smart to follow immediately, they should close their eyes and stop studying primes. They spent the next 167 years unpacking those six pages, building visualizations, writing textbooks, and turning flashes of isolated genius into ideas an undergraduate can now grasp in a semester.

On November 20, 2026, Levent Alpöge released a Lean proof of the Riemann Hypothesis produced with Claude. [The original archive had 17.37 million lines, 15.53 million of them code](https://math.mit.edu/~drew/shortgrh/). Even a later compact rewrite took 76,149 lines of code. The [Lean community](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) checked both the statement and the proof. A reader can now follow a [roadmap through the argument](https://rh-lean-roadmap.github.io/rh-lean-roadmap/paper/roadmap.pdf).

The six pages and the seventeen million lines make a beautiful pair of numbers. They’re also wildly different units. A handwritten research paper can leave an enormous amount of work to the reader. A formal proof has to give that work to the checker. The part I care about is the distance between a check that finishes today and an explanation I can understand.

The real difference today is velocity: Riemann's six pages held still while humanity caught up, and AI does not stop publishing while anyone reads. Nobody is going to clear that backlog, and nobody has to. Most mathematics papers published in 1859 were never caught up to either; time and the community singled out Riemann because hundreds of other theorems, tools, and conjectures depended on what he wrote. The same triage applies now: choose which machine discoveries deserve decades of human unpacking by watching which ones become load-bearing for other real work. Humanity has always lived with minds that outran immediate comprehension, and spending a lifetime catching up to the parts that matter is simply curiosity doing its job.

I want to be able to use a result I can’t derive and still be curious about why it works. [Try adding a few zeros of the zeta function](/by-the-numbers/riemann/). Watch the prime staircase take shape. That’s an hour I’d happily keep for myself.
