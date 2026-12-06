---
layout: post
title: "The Cost of a Context Switch Just Dropped"
date: 2026-12-14
category: "building-with-agents"
description: "Working with coding agents shortened my concentration more than my phone ever did. Context switching feels cheaper because agents hold my working memory for me, yet the hidden bill shows up in lost-in-translation work and a shrinking tolerance for sitting inside hard confusion."
series: "second-place"
tags: [attention, agents, comprehension]
---

It crept up on me. Over the last year, my concentration on any single problem got noticeably shorter, and not because of my phone. My attention quietly adapted to the thirty-second feedback loop of interacting with coding agents.

You can put a cell phone in another room and sink into two hours of uninterrupted thought. With parallel agents, the interruption cadence is the work itself.

## Context switching got cheaper, and that is the trap

The strangest part is that switching does not feel painful the way it used to. I am thinking faster about more things at once, and the subjective cost of jumping between four or five open threads feels dramatically lower.

There is a real cognitive reason for that. In 2016, [Evan Risko and Sam Gilbert](https://doi.org/10.1016/j.tics.2016.07.002) described **cognitive offloading**: using external tools to hold information so your own working memory does not have to. Context switching used to hurt so badly because returning to a hard problem meant spending fifteen minutes rebuilding your mental state from scratch. With coding agents, the harness holds your working memory for you. You click back into a terminal and the full thread, the current diff, and the next question are sitting right there.

Lower reload friction is real. It is not the same thing as free focus.

In a 2008 study on [interrupted work](https://doi.org/10.1145/1357054.1357072), Gloria Mark and colleagues found a counterintuitive pattern: interrupted knowledge workers actually worked **faster** to compensate, while paying for it in higher stress, frustration, and mental strain. A year later, [Sophie Leroy](https://doi.org/10.1016/j.obhdp.2009.04.002) named the drag left behind when you switch away from an unfinished task **attention residue**. Part of your mind stays parked on the open loop you just left.

Agents stripped away the slow reload penalty while leaving the attention residue intact. Because every switch feels cheap, I make five times as many of them.

## What gets lost in translation

The cost does not show up as broken builds. It shows up as a quieter feeling I keep hitting when I review agent output: the feeling of a master painter handing a canvas to a student to finish, stepping back, and thinking, *wait a second, that is not quite what I had in mind*.

The brushwork is competent. The tests pass. Technically, the result is kind of correct. Yet something subtle got lost in translation between the design forming in my head and the code that landed in the diff.

Cheap context switches reload the facts. They do not reload two hours of unhurried intuition, where holding an entire messy system in one head lets you feel a design seam long before you can articulate it in a prompt. When you direct six threads in forty-five-second bursts, you trade away the slow immersion where that tacit intent gets sharp.

## Why I did not slow down

Once I noticed my concentration shrinking, the obvious fix was to throttle back: run one agent at a time, close the extra terminals, and protect long stretches of single-threaded focus.

I tried. I just could not move fast enough.

Once you have felt the throughput of parallel agents shipping code, tests, and research across multiple worktrees at once, dropping back to single-threaded speed feels intolerable. You feel the slowdown immediately, long before you feel the payoff of deeper focus. So you open the second session again, and then the third.

## What happens to problems that take days

My real concern is not my own Tuesday afternoon. It is long-term human attention.

The hardest problems in engineering, mathematics, and design do not surrender inside a thirty-second prompt loop. They ask you to sit inside hours or days of unresolved confusion, holding awkward, half-formed pieces together until a non-obvious structure finally clicks.

If an entire generation trains its nervous system on rapid agent feedback loops, where every moment of friction can be sidestepped by nudging another tab, we will not lose the ability to ship fast. We risk losing the patience to stay confused long enough to discover anything genuinely new.

## What I am still figuring out

**Whether cheap context switching is a real new skill or hidden debt.** Part of me wonders if thinking faster across multiple externalized threads is genuinely an adaptive upgrade, and my unease is just nostalgia for an older rhythm of work. Another part suspects the lost-in-translation drift compounds quietly until a system hollows out six months later.

**How to defend slow confusion without feeling paralyzed.** In [All the Attention in the World](/blog/all-the-attention-in-the-world/) I tried routing review by irreversibility, and in [Catching Up to Riemann](/blog/catching-up-to-riemann/) I framed deliberate focus like going to the gym. Neither gives me a clean habit for sitting with one hard design problem for two hours while four open sessions wait right beside my editor for a ten-second answer.

**Which brushstrokes the painter still has to make.** Letting an apprentice fill in background drapery works fine. I still do not have a crisp rule for spotting, *before* I delegate, which parts of a system hold the unstated intent that blurs in translation.

---

My phone trained me to reach for a screen when I was bored. My agents trained me to switch contexts while I am working, and made the switch feel almost free. Moving faster across more problems is real, and I am not going back to single-threaded work. I just want to make sure that when a problem shows up that takes three quiet days of confusion to understand, I still have the attention span left to sit with it.
