---
layout: post
title: "Outrunning the Cheetah"
seo_title: "Outrunning the Cheetah | Why study when the model is faster?"
date: 2026-12-21
category: "building-with-agents"
description: "I hit every goal on my holiday study plan and felt like I was losing. Then I went back to a patch I got merged in a language I don't know."
tags: [learning, agents, verification, comprehension]
image:
  path: /assets/images/og/blog-outrunning-the-cheetah.png
  width: 1200
  height: 630
  alt: "Outrunning the Cheetah"
---

I made a study plan for the holidays: formal verification, tests designed to break things, containment and how trust gets earned. It had a reading list, a set of interactive guides in [By the Numbers](/by-the-numbers/), a to-do list and clear goals. I hit every goal this week, and it felt like losing the entire way.

An LLM helped me put the plan together. I wondered if that was the problem. I buy books by people who know far more than I do, though, and I feel fine about having read them. I consult experts and value their knowledge too.

The difference is that when you buy a book, you still have to read it and understand it well enough to carry it into a problem. A book can't handle the entire cognitive assignment for you. A model can.

What actually made me uncomfortable was the market value of my experience. Twenty years of knowledge felt a lot less scarce when you begin to realize anybody can out-know you with a prompt.

Two weeks ago, in [Catching Up to Riemann](/blog/catching-up-to-riemann/), I compared studying to exercise. Once you can drive everywhere, you have to decide to walk any significant distance. This week the walking felt as futile as trying to outrun a cheetah.

I used to spend hours every week reading O'Reilly books, pencil and graph paper in hand. I filled pages with bullets and charts about topics that were often only tangential to my core areas of expertise. Now AI can build something interactive for me and I interrogate it on the spot with my voice. My willingness to sit down and think carefully about complex systems has changed with it.

## Years on Lucene, an hour on Debezium

I spent years studying the internals of Lucene. I knew its data structures, how it compresses data, how it replicates data over the network, how the JVM garbage collects, what happens when nodes start failing. I knew the system well.

What I didn't know was Java, at least not well enough to contribute to core Lucene. I understood search and how a system built on Lucene behaved under stress. I still felt like a second-class citizen in that community, though, because I didn't speak the language of the codebase.

In October I hit [a bug in Debezium](https://github.com/debezium/debezium/pull/8273/). Within the hour, I had a pull request against the upstream repository. A week later, it was merged into `main`.

I still don't know Java well enough to contribute anything meaningful to a Java codebase. For that matter, I don't understand Debezium well enough to know why the lines I changed were the ones that mattered for the bug. If the maintainers had asked me to explain why the patch was correct without the model in front of me, I couldn't have done it.

When it merged, I didn't feel anything. I was glad to drop the workaround on my side, and that was about it. A Lucene patch a few years ago would have felt like I'd earned my way into the community, and done something I could be proud of. This one felt like crossing an item off a list.

## What I told the maintainers

This month the Go team published [its expectations for contributions in the LLM era](https://go.dev/blog/llm-era). A contributor is expected to have reviewed their own change and to be able to "explain every line of code changed." If they can't, a maintainer may close it without review.

I think that's reasonable. Being able to generate a patch in an hour doesn't entitle me to somebody else's attention for as long as it takes to check it.

Debezium isn't Go, and my pull request went up two months before that post. I'd have failed the part about explaining every line. So I went back to see what I had told the maintainers.

I told them the code was AI generated. I said I'd read it and tested it carefully with real databases. I said Java wasn't my best language and I might be wrong about its best practices. The pull request listed three tests that failed without the change and passed with it. It also named a decoder the change didn't cover.

A maintainer reviewed it within hours, looked into the decoder I'd left alone and found a related problem there. I opened an issue for it.

I couldn't explain every line. I could say what I'd checked, what I hadn't, and where I was likely to be wrong.

## On my own turf

A friend's startup asked me to review a prototype for data loss. I dictated a dozen scenarios into an LLM. The details of my dictation were about at the level of "segment the network." I told it to kill a process with `kill -9`; stall a process; corrupt the file metadata; and try to break it with concurrency.

In seconds, the model filled in the mechanics of my tests and added just as many failure modes I hadn't mentioned. They were decent. All were real ways the system could lose data. Would I have thought of them eventually? Probably. That left me with the question I'd been avoiding all week: why bother developing expertise in the first place when the models can outrun you?

## Why bother

The easy answer is that somebody has to check the model's work. On Debezium that was the maintainers. On the prototype, my friend asked me.

I don't believe that answer will hold for very long. In July I wrote that "[a human still has to ask](/blog/review-was-never-the-gate/) whether that invariant protects the customer." I've changed my mind. The models keep getting smarter. The one that filled in my test cases in seconds will be better than I am at choosing among them, if it isn't already. Even the Go team calls its rule "just our current answer."

There's another line in the Go post that I expect to last longer: "Accountability for contributions to Go rests with people, not AI or other tools."

In [Bonded Experts](/blog/bonded-experts/), I asked which mistake the party selling the automation is willing to pay for. A smarter model can write better tests than I can. It can probably map a system's limits better than I can too. What it can't do is decide how much of that map I should bet on.

Asking a model when to stop trusting a model returns another estimate from something that doesn't pay for it when it's wrong. Whoever carries the cost has to understand the failure modes well enough to decide what to promise and where the promise stops.

That's why the Debezium pull request worked even though I couldn't explain the Java. The part that did the real work was the boundary I drew around it: what I'd tested against real databases, where my knowledge ended, and the decoder I hadn't covered. That uncovered decoder is exactly where the maintainer looked and found the related problem. I couldn't vouch for every line, so I was careful about what I was and wasn't claiming.

Every topic on my holiday study plan is about failure, boundaries and trust. I was already studying for the job that's left, even if it felt like losing all week.

I used to study so I could eventually earn a seat in a codebase like Lucene. That's probably gone, and nothing I've replaced it with feels quite as good.

You don't exercise because you think you'll outrun a cheetah. I'm opening the study plan again tomorrow.
