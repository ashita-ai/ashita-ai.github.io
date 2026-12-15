---
layout: post
title: "Two Projects, Two Verifiers"
seo_title: "Two Projects, Two Verifiers: AI Creation vs Verification"
date: 2026-12-14
category: "building-with-agents"
description: "An album judged by ear and 36 field guides audited in code. Creation got cheap overnight; only an external verifier keeps fluent errors out."
tags: [agents, verification, provenance, creativity]
image:
  path: /assets/images/og/blog-two-projects-two-verifiers.png
  width: 1200
  height: 630
  alt: "Two Projects, Two Verifiers"
related_guides:
  - slug: midi
    title: "MIDI by the Numbers"
    prompt: "Hear a six-note chord smear across 3.2 ms on a 3,125 B/s wire, and try the 10x slow-play model."
  - slug: data
    title: "Data by the Numbers"
    prompt: "Compare $240.05 vs. $0.49 S3 GET bills on the same 10 GB and test compaction payback."
  - slug: game-theory
    title: "Game Theory by the Numbers"
    prompt: "Play round 99 of RAND's 1950 experiment and test the Grim Trigger vs. Tit for Tat thresholds."
---

I have been working on two projects that sit at exact opposite ends of collaborating with AI, and working on both at once stopped me from treating "AI collaboration" as a single question.

The first is an album. I am not just asking a chatbot for synth tips. I use AI to write and revise MIDI parts, generate harmonic and rhythmic variations, add subtle humanization, and program piano parts I am actively teaching myself to play. I bring the emotional arc, the sonic references, my own instrument and effect choices, and the ear that judges every bounce across mix revisions. I know immediately when a passage works or falls flat, even when I could not have written the MIDI variation from scratch.

The second is [By the Numbers](/by-the-numbers/), a collection of thirty-six interactive field guides across music, software, physics, math, and public systems. Here the relationship flips. The editorial method is mine: start from a handful of concrete numbers, explain the mechanism behind them, and hand the reader a small browser model that prints its assumptions. I hand that method to AI models to help research, draft, code, and audit. In domains where I am already a practitioner (databases, data systems, distributed systems, startup equity), I verify the outputs directly. Outside those domains, I verify that the process was followed and rely on external checks for the facts.

When I brought that tension to Reddit to ask where other builders and creators draw the line, nobody defended a magic percentage of human input. The distinction people kept coming back to was whether someone competent verified the output before putting it in front of an audience.

## Two very different failure modes

Arguments about AI work usually tangle three separate questions together: whether the work is genuinely yours, whether you lied about how it was made, and whether anyone bothered to check it.

The first two are old questions. A record producer who cannot play every instrument on a track still owns the record, and nobody lists a compressor plugin or a synth preset designer in the liner notes. Taking credit for something you pretended to record live in an analog room would be a lie about provenance, not an AI problem. The test is whether a reader or listener would feel misled if they knew how the work was made.

The third question is where slop actually comes from: publishing output that nobody competent checked or cared about. Plenty of human-written content fails that test, and AI-assisted work doesn't fail it automatically.

That is where my two projects split sharply, and why *By the Numbers* carries far more risk than the album.

On the album, my ear is the verifier, and failures are audible. A repetitive piano phrase, a bass entrance landing on top of the wrong note, or a flourish that feels too busy announces itself on the first listen. Most sessions are iterative rejections: cut the busy variation back to twenty percent, leave more silence between phrases, pull an ending back from bright to restrained. The subtler danger is unknown unknowns: you can only reject what your ear notices is wrong, so without learning the underlying mechanics you risk converging on whatever defaults the tools make easy.

On *By the Numbers*, knowing the process does not verify the output. Process tells you how an answer *should* be built, not whether *this* number is right. Worse, the failures are silent. A flawed derivation, a misread paper, or a mismatched denominator reads just as smoothly as a sound one, and readers trust a page with equations and citations.

## How creation outran verification

The irony is that *By the Numbers* started specifically to fix the album's blind spot.

I wanted to understand harmony mechanically instead of guessing by ear, so I dumped a messy pile of half-formed questions about chords into Claude to brainstorm a teaching structure. Out of that came one standalone page, [Chords by the Numbers](/by-the-numbers/chords/), followed quickly by practical fixes like making Web Audio play on an iPhone with the silent switch on and adding an interactive effects lab.

The format worked well enough that I expanded it across seven more music guides ([Rhythm](/by-the-numbers/rhythm/), [Blues](/by-the-numbers/blues/), [Jazz Harmony](/by-the-numbers/jazz-harmony/), [Synthesis](/by-the-numbers/synthesis/), [MIDI](/by-the-numbers/midi/), [Voice](/by-the-numbers/voice/), and [Guitar and Bass](/by-the-numbers/guitar-and-bass/)) and then outward into databases, distributed systems, energy grids, fluid dynamics, relativity, game theory, housing, and healthcare.

While I built the first dozen guides slowly, I stayed close to the loop and the output held together. Once the series scaled rapidly past thirty guides, creation outran verification, and the silent failure mode hit hard.

Independent reviews across separate models caught roughly forty errors and framing slips that had already shipped to the site:

- [Cryptography](/by-the-numbers/cryptography/) claimed erasing one bit costs a hundred-millionth of a green photon's energy (the real room-temperature ratio is roughly 1/130, off by a factor of a million) and called TCP's tunable initial congestion window a hard protocol cap.
- [Time](/by-the-numbers/time/) multiplied 38.6 microseconds of daily GPS clock drift by the speed of light and called the resulting 11.6 km/day raw displayed position drift, skipping the fact that a GPS receiver solves for clock offset directly.
- [Gravity](/by-the-numbers/gravity/) stated that a second body makes orbits chaotic (two bodies are integrable; chaos starts at three). [Water](/by-the-numbers/water/) put 1,233.5 tonnes at seven Boeing 737s instead of fifteen or sixteen. [Healthcare Spending](/by-the-numbers/healthcare-spending/) ran a national CMS per-capita figure through a household deductible model and printed `Gini = 0.80` in a heading above a formula that evaluated to `0.62`.
- Even a freshly spun-out guide, [AI Compute & Tokens](/by-the-numbers/ai-compute/), opened with a single-H100 token rate for 140 GB of FP16 weights before mentioning farther down that an H100 has 80 GB of memory, and described a 100%-saturated memory bus as "99.7% idle."

After I rebuilt the weakest guides and cut more than 10,000 words of repetition, a second independent audit caught subtle mistakes across thirteen *more* guides that had survived the first sweep:

- [Game Theory](/by-the-numbers/game-theory/) cited a `0.50` continuation threshold for Tit for Tat; under those exact payoffs with no noise, `0.50` is the threshold for Grim Trigger, while Tit for Tat requires `2/3` (Axelrod, Proposition 2).
- [Postgres](/by-the-numbers/postgres/) compressed the `2^32` transaction-ID cycle and the `2^31` comparison window into a single figure.
- [Data](/by-the-numbers/data/) evaluated small-file compaction payback over only the first month instead of all remaining scans before table expiry, and blended Apache Iceberg v2 manifest lists with Delta Lake's transaction log.
- [Housing](/by-the-numbers/housing/) described Evan Mast's 45-to-70 moving-chain estimate as vacancies rather than movers from below-median-income neighborhoods per 100 new residents.

Every single one of those passages sounded authoritative, rendered cleanly, and passed a quick skim.

## Why a warning label is not enough

When I asked readers whether flagging the AI-assisted process clearly was enough, or whether I should unpublish every topic where I am not personally a domain specialist, two competing arguments landed hard.

The case for publishing openly is the same argument behind Wikipedia: several of these guides began as tools to teach myself, and putting the models, assumptions, sources, and revision history on the public web turns private notes into artifacts that readers can inspect, test, and correct.

The sharpest counterargument came in a single sentence: *even with a disclaimer on the explainers, once those get scraped or cited elsewhere, the context usually disappears anyway.*

That objection is dead right, and it raises the bar. A disclaimer protects a reader who lands on the page. It does nothing when a figure gets pasted into a Slack thread, summarized by a search engine, or ingested into a training corpus with the caveat stripped off. Disclosure is necessary so nobody is misled about provenance. It is never a license to ship sloppy numbers behind a warning label.

## Creation process vs. verification process

To publish responsibly, I had to split the workflow into two separate disciplines: how a guide gets created, and how it earns the right to stay live.

**The creation process** is fast and generative. Pick one concrete organizing question a reader can test in the browser: Why does scanning the same 10 GB on S3 cost $240.05 or 49 cents? When does a larger certificate chain cost an HTTPS connection an extra round trip across the ocean? Use AI models to explore mechanisms, draft prose, and build browser widgets that make invisible scales tangible (such as borrowing [MIDI's](/by-the-numbers/midi/) slow-motion playback idea to stretch a 4.8-millisecond GPU weight fetch or a 40-millisecond fiber stall into seconds you can watch).

**The verification process** has to be adversarial, mechanical, and external to the model that wrote the draft. Asking the same generator to grade its own homework mostly confirms its own blind spots. What actually caught errors was layering five independent gates:

1. **Cross-model adversarial editing.** Handing finished guides to separate models prompted as skeptical editors who test the live widgets, rank what teaches against what sprawls, and hunt for overclaims. That pass drove the structural rebuilds of [Data](/by-the-numbers/data/), [Game Theory](/by-the-numbers/game-theory/), [Healthcare Spending](/by-the-numbers/healthcare-spending/), [Time](/by-the-numbers/time/), and [Cryptography](/by-the-numbers/cryptography/), plus spinning out [AI Compute & Tokens](/by-the-numbers/ai-compute/) and [Traffic and Routing](/by-the-numbers/traffic-and-routing/).
2. **Out-of-band code recomputation.** Dispatching fast, narrow verification passes whose sole job is extracting constants and equations from prose and JavaScript, recomputing every figure independently in Python, and checking every citation against primary sources (RFCs, NIST FIPS, AHRQ and CMS tables, USGS and NOAA datasets, and original papers, with zero Wikipedia links).
3. **Automated browser and CI checks.** Running static HTML and JS validators, a Playwright suite that loads the hub and all 36 guides at mobile (`390px`) and desktop (`1320px`) widths to verify controls, overflow, and anchors, and a GitHub Actions gate that validates the corrections log before deployment.
4. **Visible provenance on every landing page.** Placing a quiet `AI-assisted (methods)` link in the top kicker and `Last verified` line of every guide, pointing back to the [By the Numbers](/by-the-numbers/#verification) hub where the models used, conflict notes, client-side privacy guarantee, and educational scope are stated plainly.
5. **Public corrections.** Logging real mistakes in an expandable daily corrections log instead of silently editing embarrassing numbers out of history.

Verification now takes far more time and attention than generating the first draft.

## Where the line sits

During the sprint past thirty guides, I was publishing fluent math faster than I could verify it. A warning label does not fix that once a bad figure leaves the page. The only rule that keeps the work honest is not publishing a guide faster than the verification pipeline can clear it, and keeping the methods and corrections visible.

Even with those five checks in place, two gaps stay open.

On the album, my ear catches anything obviously bad, yet I still do not always know when a part sounds good merely because it sits comfortably inside what the tool makes effortless. Learning piano, theory, and synthesis narrows that blind spot slowly.

On *By the Numbers*, out-of-band Python catches arithmetic errors reliably and Playwright catches broken layouts every time. The second-round catches (Grim Trigger at `0.50` versus Tit for Tat at `2/3`, or Mast's movers versus vacancies) were conceptual, not arithmetic. I still do not have a mechanical way to guarantee those get caught before hitting publish, which is why the public corrections log stays on the site.
