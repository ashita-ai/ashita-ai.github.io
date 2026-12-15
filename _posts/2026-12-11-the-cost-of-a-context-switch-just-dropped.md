---
layout: post
title: "The Cost of a Context Switch Just Dropped"
seo_title: "The Cost of a Context Switch Just Dropped: Coding Agents"
date: 2026-12-11
category: "building-with-agents"
description: "Switching between four coding sessions feels nearly free. I’m more interested in what happens to the problem I left behind."
series: "second-place"
tags: [attention, agents, comprehension]
image:
  path: /assets/images/og/blog-the-cost-of-a-context-switch-just-dropped.png
  width: 1200
  height: 630
  alt: "The Cost of a Context Switch Just Dropped"
---

I tried going back to one coding agent at a time. I missed the parallelism. I also missed being able to stay with a problem for an hour.

Over the last year, I’ve found it harder to stay with one problem. I suspect I’ve trained myself to expect the next small result every thirty seconds. I haven’t timed it.

You can put a cell phone in another room and sink into two hours of uninterrupted thought. With parallel agents, the interruption cadence is the work itself.

## Context switching got cheaper, and that is the trap

The strangest part is that switching does not feel painful the way it used to. I am thinking faster about more things at once, and the subjective cost of jumping between four or five open threads feels dramatically lower.

There is a real cognitive reason for that. In 2016, [Evan Risko and Sam Gilbert](https://doi.org/10.1016/j.tics.2016.07.002) described **cognitive offloading**: using external tools to hold information so your own working memory does not have to. Context switching used to hurt so badly because returning to a hard codebase meant spending what felt like fifteen or twenty minutes rebuilding your mental state from scratch. With coding agents, the harness holds your working memory for you. You click back into a terminal and the full thread, the current diff, and the next question are sitting right there.

In a 2008 study on [interrupted work](https://doi.org/10.1145/1357054.1357072), Gloria Mark and colleagues found a counterintuitive pattern: interrupted knowledge workers actually worked **faster** to compensate, while paying for it in higher stress, frustration, and mental strain. A year later, [Sophie Leroy](https://doi.org/10.1016/j.obhdp.2009.04.002) named the drag left behind when you leave a task unfinished **attention residue**. Part of your mind stays parked on the open loop you just walked away from.

An agent session waiting on tool calls or a diff review is an unfinished task by definition. Every open terminal leaves a little of that residue behind, and because each switch feels cheap, I make far more of them.

## What gets lost in translation

The cost does not show up as broken builds. It shows up as a quieter feeling I keep hitting when I review agent output: the feeling of a master painter handing a canvas to a student to finish, stepping back, and thinking, *wait a second, that is not quite what I had in mind*.

The tests pass and the code is competent, yet something subtle drifted between the design forming in my head and what landed in the diff.

Two separate forces are at work here. Delegation alone introduces drift from your intent, even with a single agent and your full focus. What rapid context switching adds is that you stop catching the drift in review, because you are inspecting the canvas in a forty-five-second burst instead of holding the entire system in your head. Cheap switches reload the facts; they do not reload two hours of unhurried intuition where tacit intent gets sharp.

## Why I did not slow down, and what might actually work

Once I noticed my concentration shrinking, the obvious fix was to throttle back: run one agent at a time, close the extra terminals, and protect long stretches of single-threaded focus.

Once you have felt the throughput of parallel agents shipping code, tests, and research across multiple worktrees at once, dropping back to single-threaded speed feels intolerable. You feel the slowdown immediately, long before you feel the payoff of deeper focus. So you open the second session again, and then the third.

Still, the thirty-second cadence is partly a choice about how you use the harness, not a law of physics. If throttling back to one thread is a non-starter, the real lever is stretching the task horizon so the interruption interval changes from thirty seconds to thirty minutes.

That is the concrete experiment I am starting to test: before entering a two-hour focus block, give every open agent session a self-contained twenty-to-thirty-minute specification with clear completion criteria and compressed check-ins, close the terminal panes, and sit with one hard design problem until the block ends. I want to know whether batching interruptions costs me throughput and whether I catch more mistakes. I haven’t measured either yet.

## Problems that take days

I know how easily this starts to sound like every past moral panic about a new medium, from Socrates worrying about writing to *"Is Google Making Us Stupid?"* Most of those panics underestimated how well people adapt. What feels different here is that television, web search, and smartphones interrupted leisure or competed from outside the task. Parallel coding agents build a thirty-second interruption rhythm directly into the work itself.

The hardest problems in engineering, mathematics, and design rarely surrender inside a thirty-second prompt loop. They ask you to sit inside hours or days of unresolved confusion, holding awkward, half-formed pieces together until a non-obvious structure clicks. When every moment of friction can be sidestepped by nudging another tab, staying confused long enough to find the right framing takes deliberate effort.

Part of me wonders whether this unease is just nostalgia for an older way of working, and whether moving quickly across externalized threads is a real skill I’m still bad at. Another part suspects unreviewed drift compounds quietly until an architecture hollows out six months later.

Even the twenty-minute batching experiment has an obvious failure mode: it works cleanly on well-defined engineering work, and breaks down the moment an agent hits an edge case and asks a clarifying question five minutes in. In [Catching Up to Riemann](/blog/catching-up-to-riemann/) I framed deliberate practice as intentional friction, yet I still do not have a reliable rule for spotting, before I delegate, which parts of a system carry the unstated intent that blurs in translation.
