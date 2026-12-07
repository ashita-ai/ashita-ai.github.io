---
layout: post
title: "Catching Up to Riemann"
date: 2026-12-11
category: "architecture"
description: "Ashita holds an unresolved tension: By the Numbers tries to make complex systems legible to humans, while Second Place accepts that machines may outrun our comprehension. Software is becoming the new assembly, practice is moving to the gym, and spending decades catching up to smarter minds is what curiosity has always been."
series: "second-place"
tags: [comprehension, agents, attention, architecture]
---

There is a contradiction running down the middle of this site. [By the Numbers](/by-the-numbers/) tries to make complex systems legible to a curious human; the *Second Place* essays (starting with [The Supervisor Was Supposed to Be Smarter](/blog/the-supervisor-was-supposed-to-be-smarter/) and [What We Called Pattern Matching](/blog/what-we-called-pattern-matching/)) accept that machines are already outrunning human comprehension on checkable problems.

I do not want to smooth that tension out. It is the actual subject: what does it mean to stay technically competent, curious, and awake when technical output becomes abundant?

## Software is the new assembly

Machine code turned into assembly. Assembly turned into C. C turned into Python. Every time the abstraction climbed, the generation closer to the metal worried the next generation would never really understand computers. Expertise did not vanish; it moved up a floor. Raw source code is starting to look very little different from assembly.

Asking how to preserve yesterday's exact ten-year craft may be the wrong question altogether. Creative destruction is real, and evolution is the strongest force in nature and in markets, reshaping technology and knowledge just as relentlessly as biology.

Job markets are shifting fast, and static memorized skill will not protect anyone. What travels across shifts is adaptability (learning to dance with systems whose capabilities move quarterly) paired with experimental discipline: designing clean tests, bounding blast radius, and learning from measured outcomes.

## The gym, and the risk of cognitive surrender

Higher abstractions do not make all practice obsolete; they change which reps are the warehouse pallet and which are the barbell. Nobody needs to hand-assemble boilerplate anymore, just as nobody hauls freight by hand for fitness.

For almost all of human history, physical fitness was involuntary. You walked, lifted, hauled, and ran because daily survival forced you to. Then cars, elevators, and machines removed the need to practice physical strength.

Did humans stop developing strength and endurance? No. We built gyms, laced up running shoes, and started doing it intentionally. And just as obviously, not everyone did. Once movement became optional, society split between people who chose friction on purpose and people who surrendered to convenience.

That is how human expertise works once machines remove the need to practice. We will develop it the same way we run and exercise now: intentionally, and probably not everyone will.

Cognitive exercise is even harder to sustain than physical exercise. Running gives you visible feedback in energy, health, and race times. Taking the slow, manual path on a hard technical problem for an abstract future payoff goes straight against human nature, and it is especially brutal for recent computer science graduates entering a job market where peers using agents move five times faster.

Muscle building is uncomfortable. It feels difficult, and the difficulty is the entire mechanism. Nobody walks into a gym, watches a forklift lift a barbell a hundred times cleaner than they can, and celebrates that they no longer have to lift. If the goal is moving pallets across a warehouse, use the forklift; that is bad friction. If the goal is keeping your muscles from atrophying, outsourcing the resistance defeats the point; that is good friction.

My real concern is **cognitive surrender**: mistaking the barbell for a warehouse pallet, and quietly letting our own judgment, skepticism, and curiosity atrophy because an agent on our desk makes thinking feel optional.

I can already feel a version of this happening to my own concentration. Working alongside parallel agents has me shifting my attention in very short bursts, far more than my phone ever did. You can put a phone in another room and sink into two hours of deep work. When the work itself arrives in thirty-second bursts across half a dozen open sessions, sustained focus stops being the default and becomes something you have to defend on purpose.

## Three tiers, not two

The mistake is treating human understanding as all-or-nothing, either auditing every line yourself or giving up completely. In practice, there are three distinct relationships you can have with a complex system:

1. **Operating the black box.** You treat the internals as a [bonded](/blog/bonded-experts/) box wrapped in safety checks and reversibility, the way an MRI technician operates a superconducting scanner within a strict safety envelope or a driver uses a modern car. For commodities, this is sane and necessary. If it becomes your only mode, it slides into cognitive surrender.
2. **Appreciating the beauty.** This is the middle ground, and it allows some blindness. You do not need to verify every lemma of a proof or read a million lines of Postgres C code to feel the shape of a system, push an interactive model until it bends, and appreciate why the underlying math is elegant. That is where [By the Numbers](/by-the-numbers/) lives.
3. **Pushing the boundary.** Here, almost zero blindness is allowed. If you want to break through a frontier, whether that is a new theorem, a database merge engine that survives real Postgres kernel traps, or a piece of music that genuinely surprises an ear, you have to see the whole seam and stay inside the friction.

Knowing which tier you are in for any given problem keeps you grounded. Nobody needs tier-three mastery of everything, yet everyone needs a few domains where they still lift the barbell themselves and a habit of visiting tier two so the world never turns completely opaque.

## Catching up to Riemann

In November 1859, Bernhard Riemann presented [six handwritten manuscript pages](https://www.claymath.org/collections/riemanns-1859-manuscript/) (ten printed pages in the Berlin Academy's *Monatsberichte*) on the distribution of prime numbers, a paper I traced in [Riemann by the Numbers](/by-the-numbers/riemann/).

Almost nobody alive in 1859 could keep up with Riemann in real time. The same was true of Newton, Galois, and Ramanujan. Did humanity look at Riemann and say, "You are too intelligent, we cannot follow you, so we are going to close our eyes and stop studying this"?

Of course not. Mathematicians spent the next 167 years unpacking those six pages, checking the zeros, building visualizations, writing textbooks, and turning flashes of isolated genius into ideas an undergraduate can now grasp in a semester, right up to [last month's machine-checked Lean proof](/blog/the-supervisor-was-supposed-to-be-smarter/) sitting in a repository waiting for humans to digest it too.

The difference today is velocity: Riemann's paper held still while we caught up, and AI does not stop publishing while we read. We will not clear that backlog, and we do not have to. Humanity has always lived with minds that outran our immediate comprehension; spending our lives catching up to parts of what machines discover is simply curiosity doing its job.

## What I am still figuring out

**Where tier-three work lives when frontiers outgrow one brain.** If pushing a boundary allows almost zero blindness, what happens when a frontier becomes genuinely too large for any single human mind to hold at once? I suspect tier three becomes a deliberate human-AI duet where the person chooses which ugly seam to stare at without blinking, while the machine holds the surrounding scaffolding.

**Which barbells I refuse to give up.** Every month, another task I used to do by hand gets faster to delegate. Picking which hard cognitive reps I intentionally keep for myself, not because I am faster than the model, but because I do not want to lose the muscle, is becoming a weekly discipline.

**Whether most people will choose the gym.** Physical fitness became optional a century ago, and the results are mixed at best. Cognitive convenience is far more seductive than an elevator. I do not know what a culture looks like if cognitive exercise becomes a minority hobby.

---

The apparent contradiction running down the middle of this site dissolves once you stop treating understanding as all-or-nothing. The *Second Place* essays are about accepting reality without pride: machines now out-think any one of us across a growing map of checkable problems, and we need [bonded experts](/blog/bonded-experts/), reversibility, and [honest filters](/blog/automated-pascal/) to operate safely alongside them. [By the Numbers](/by-the-numbers/) is the refusal of cognitive surrender. You do not stop studying Riemann because Riemann got there first, and you do not stop lifting weights because forklifts exist. You keep learning the shape of the world, because seeing how it actually works is still worth the friction.
