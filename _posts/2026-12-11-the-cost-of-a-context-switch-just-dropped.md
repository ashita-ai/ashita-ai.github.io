---
layout: post
title: "The Cost of a Context Switch Just Dropped"
date: 2026-12-11
category: "building-with-agents"
description: "Working with coding agents shortened my concentration more than my phone ever did. Context switching feels cheaper because agents hold my working memory for me, yet the Jevons paradox kicks in, attention residue maxes out across open loops, and changing the cadence takes deliberate harness design."
series: "second-place"
tags: [attention, agents, comprehension]
image:
  path: /assets/images/og/blog-the-cost-of-a-context-switch-just-dropped.png
  width: 1200
  height: 630
  alt: "The Cost of a Context Switch Just Dropped"
---

It crept up on me. Over the last year, my concentration on any single problem got noticeably shorter, and not because of my phone. My attention quietly adapted to the thirty-second feedback loop of interacting with coding agents.

You can put a cell phone in another room and sink into two hours of uninterrupted thought. With parallel agents, the interruption cadence is the work itself.

## Context switching got cheaper, and that is the trap

The strangest part is that switching does not feel painful the way it used to. I am thinking faster about more things at once, and the subjective cost of jumping between four or five open threads feels dramatically lower.

There is a real cognitive reason for that. In 2016, [Evan Risko and Sam Gilbert](https://doi.org/10.1016/j.tics.2016.07.002) described **cognitive offloading**: using external tools to hold information so your own working memory does not have to. Context switching used to hurt so badly because returning to a hard codebase meant spending what felt like fifteen or twenty minutes rebuilding your mental state from scratch. With coding agents, the harness holds your working memory for you. You click back into a terminal and the full thread, the current diff, and the next question are sitting right there.

Lower reload friction is real. It is not the same thing as free focus.

In a 2008 study on [interrupted work](https://doi.org/10.1145/1357054.1357072), Gloria Mark and colleagues found a counterintuitive pattern: interrupted knowledge workers actually worked **faster** to compensate, while paying for it in higher stress, frustration, and mental strain. A year later, [Sophie Leroy](https://doi.org/10.1016/j.obhdp.2009.04.002) named the drag left behind when you leave a task unfinished **attention residue**. Part of your mind stays parked on the open loop you just walked away from.

An agent session waiting on tool calls or a diff review is an unfinished task by definition. Parallel agents do not merely leave attention residue intact; they maximize it, turning every open terminal into a live open loop. And because each switch feels cheap, I make far more of them. It is the Jevons paradox applied to attention: when the perceived cost of an action drops, total consumption climbs.

## What gets lost in translation

The cost does not show up as broken builds. It shows up as a quieter feeling I keep hitting when I review agent output: the feeling of a master painter handing a canvas to a student to finish, stepping back, and thinking, *wait a second, that is not quite what I had in mind*.

The brushwork is competent. The tests pass. Technically, the result is sound. Yet something subtle drifted between the design forming in my head and the code that landed in the diff.

Two separate forces are at work here. Delegation alone introduces drift from your intent, even with a single agent and your full focus. What rapid context switching adds is that you stop catching the drift in review, because you are inspecting the canvas in a forty-five-second burst instead of holding the entire system in your head. Cheap switches reload the facts; they do not reload two hours of unhurried intuition where tacit intent gets sharp.

## Why I did not slow down, and what might actually work

Once I noticed my concentration shrinking, the obvious fix was to throttle back: run one agent at a time, close the extra terminals, and protect long stretches of single-threaded focus.

I tried. I just could not move fast enough.

Once you have felt the throughput of parallel agents shipping code, tests, and research across multiple worktrees at once, dropping back to single-threaded speed feels intolerable. You feel the slowdown immediately, long before you feel the payoff of deeper focus. So you open the second session again, and then the third.

Still, the thirty-second cadence is partly a choice about how you use the harness, not a law of physics. If throttling back to one thread is a non-starter, the real lever is stretching the task horizon so the interruption interval changes from thirty seconds to thirty minutes.

That is the concrete experiment I am starting to test: before entering a two-hour focus block, give every open agent session a self-contained twenty-to-thirty-minute specification with clear completion criteria and compressed check-ins, close the terminal panes, and sit with one hard design problem until the block ends. Same parallel throughput, ten times fewer open-loop pings.

## What happens to problems that take days

My deeper concern is not my own Tuesday afternoon. It is long-term human attention.

I know how easily that sounds like every past moral panic about a new medium, from Socrates worrying about writing to television to *"Is Google Making Us Stupid?"* Most of those panics underestimated how well people adapt. What feels different here is the boundary from paragraph two: television, web search, and smartphones interrupted leisure or competed from outside the task. Parallel coding agents build the thirty-second interruption rhythm directly into the core production loop of deep technical work.

The hardest problems in engineering, mathematics, and design do not surrender inside a thirty-second prompt loop. They ask you to sit inside hours or days of unresolved confusion, holding awkward, half-formed pieces together until a non-obvious structure finally clicks. If an entire generation trains its nervous system on rapid agent feedback loops where every moment of friction can be sidestepped by nudging another tab, we will not lose the ability to ship fast. We risk losing the patience to stay confused long enough to discover anything genuinely new.

## What I am still figuring out

**Whether stretching the task horizon actually holds under pressure.** Giving agents twenty-minute specs works cleanly on well-defined engineering work. The moment an agent hits an unexpected edge case or asks a clarifying question five minutes in, the thirty-second slot machine starts pulling you back.

**Whether cheap switching is a real new skill or hidden debt.** Part of me wonders if thinking faster across multiple externalized threads is genuinely an adaptive upgrade, and my unease is just nostalgia for an older rhythm of work. Another part suspects the unreviewed drift compounds quietly until an architecture hollows out six months later.

**Which brushstrokes the painter still has to make.** In [All the Attention in the World](/blog/all-the-attention-in-the-world/) I sorted review by irreversibility, and in [Catching Up to Riemann](/blog/catching-up-to-riemann/) I framed deliberate practice like going to the gym. Letting an apprentice fill in background drapery works fine. I still do not have a crisp rule for spotting, *before* I delegate, which parts of a system hold the unstated intent that blurs in translation.

---

My phone trained me to reach for a screen when I was bored. My agents trained me to switch contexts while I am working, and made the switch feel almost free. Moving faster across more problems is real, and I am not going back to single-threaded work. Changing the cadence from thirty seconds to thirty minutes is the best lever I see to keep the speed without losing the attention span to sit with a problem that takes three quiet days of confusion to crack.
