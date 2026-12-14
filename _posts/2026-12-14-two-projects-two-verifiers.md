---
layout: post
title: "Two Projects, Two Verifiers"
seo_title: "Two Projects, Two Verifiers: AI Creation vs Verification"
date: 2026-12-14
published: false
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

One project has strong output judgment and weaker input mechanics. The other has strong input method and uneven output verification. Both have heavy human direction.

I brought this exact tension to Reddit to see where other builders and creators drew the line. The sharpest responses converged on the same point: nobody buys a magic "percent human input" threshold. The real split is not music versus writing. It is whether a competent verifier stands between the tool and the audience.

## Slop is a verification failure, not an AI failure

Most arguments about AI work tangle three separate concepts together: creativity, cheating, and slop.

**Creativity** is direction plus selection under taste. A record producer who cannot play every instrument on a track is still an author, and a film director who does not operate the camera still owns the film. Calling a sourdough loaf "cheating" because the baker used a stand mixer misses the point, and so does pretending sampling and presets have not been standard in music for decades. What makes the work yours is that your judgment decides what stays and what gets cut.

**Cheating** requires a broken rule or a lie about provenance. Nobody credits a compressor plugin or a synth preset designer in the liner notes, yet claiming you tracked every part live in an analog room when you did not would be deception. Taking credit for work you did not do is an old problem, not an AI problem. The test is simple: would a reader or listener feel misled if they knew how it was made?

**Slop** is output nobody competent verified or cared about before publishing. AI involvement is neither necessary nor sufficient for slop. Plenty of human-written content is slop, and verified AI-assisted work is not.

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

Not one of those passages looked like slop. Every single one sounded authoritative, rendered cleanly, and passed a quick skim. That is what happens when drafting gets fifty times cheaper while verification stays just as unforgiving as ever.

## Why a warning label is not enough

When I asked readers whether flagging the AI-assisted process clearly was enough, or whether I should unpublish every topic where I am not personally a domain specialist, two competing arguments landed hard.

The case for publishing openly is the same argument behind Wikipedia: several of these guides began as tools to teach myself, and putting the models, assumptions, sources, and revision history on the public web turns private notes into artifacts that readers can inspect, test, and correct.

The sharpest counterargument came in a single sentence: *even with a disclaimer on the explainers, once those get scraped or cited elsewhere, the context usually disappears anyway.*

That objection is dead right, and it raises the bar. A disclaimer protects a reader who lands on the page. It does nothing when a figure gets pasted into a Slack thread, summarized by a search engine, or ingested into a training corpus with the caveat stripped off. Disclosure is necessary so nobody is misled about provenance. It is never a license to ship sloppy numbers behind a warning label.

## Creation process vs. verification process

To publish responsibly, I had to split the workflow into two separate disciplines: how a guide gets created, and how it earns the right to stay live.

**The creation process** is fast and generative. Pick one concrete organizing question a reader can test in the browser: Why does scanning the same 10 GB on S3 cost $240.05 or 49 cents? When does a larger certificate chain cost an HTTPS connection an extra round trip across the ocean? Use AI models to explore mechanisms, draft prose, and build browser widgets that make invisible scales tangible (such as borrowing [MIDI's](/by-the-numbers/midi/) slow-motion playback idea to stretch a 4.8-millisecond GPU weight fetch or a 40-millisecond fiber stall into seconds you can watch).

**The verification process** has to be adversarial, mechanical, and external to the model that wrote the draft. As I argued in [Bonded Experts](/blog/bonded-experts/) and [Review Was Never the Gate](/blog/review-was-never-the-gate/), asking the same generator to grade its own homework mostly confirms its own blind spots. What actually caught errors was layering five independent gates:

1. **Cross-model adversarial editing.** Handing finished guides to separate models prompted as skeptical editors who test the live widgets, rank what teaches against what sprawls, and hunt for overclaims. That pass drove the structural rebuilds of [Data](/by-the-numbers/data/), [Game Theory](/by-the-numbers/game-theory/), [Healthcare Spending](/by-the-numbers/healthcare-spending/), [Time](/by-the-numbers/time/), and [Cryptography](/by-the-numbers/cryptography/), plus spinning out [AI Compute & Tokens](/by-the-numbers/ai-compute/) and [Traffic and Routing](/by-the-numbers/traffic-and-routing/).
2. **Out-of-band code recomputation.** Dispatching fast, narrow verification passes whose sole job is extracting constants and equations from prose and JavaScript, recomputing every figure independently in Python, and checking every citation against primary sources (RFCs, NIST FIPS, AHRQ and CMS tables, USGS and NOAA datasets, and original papers, with zero Wikipedia links).
3. **Automated browser and CI checks.** Running static HTML and JS validators, a Playwright suite that loads the hub and all 36 guides at mobile (`390px`) and desktop (`1320px`) widths to verify controls, overflow, and anchors, and a GitHub Actions gate that validates the corrections log before deployment.
4. **Visible provenance on every landing page.** Placing a quiet `AI-assisted (methods)` link in the top kicker and `Last verified` line of every guide, pointing back to the [By the Numbers](/by-the-numbers/#verification) hub where the models used, conflict notes, client-side privacy guarantee, and educational scope are stated plainly.
5. **Public corrections.** Logging real mistakes in an expandable daily corrections log instead of silently editing embarrassing numbers out of history.

Verification now takes far more time and attention than generating the first draft. It is also the exact layer that justifies putting the work in public.

## Pride, responsibility, and where the line sits

Once you separate creation from verification, the personal questions become straightforward.

Am I being irresponsible with the album? No, even though AI is doing far more than suggesting synth settings. Having AI write and revise MIDI parts and variations while I direct the mood, reject bad passes, swap instruments, and shape every mix by ear harms nobody, as long as I am honest about how it was made and do not copy another artist's voice or recordings.

Was I flirting with irresponsibility on *By the Numbers* during the rapid-expansion sprint? Yes. Publishing fluent math faster than I could verify it broke the implicit contract with the reader, and a warning label alone would not have fixed it once those claims left the page. What puts it back on solid ground is closing that gap structurally: open provenance on every page, public corrections, multi-pass external verification, and one hard rule going forward. Never publish a guide faster than the verification pipeline can clear it.

As for pride, tie it strictly to what you can vouch for. On the album, I can vouch for the emotional direction, the sonic curation, every rejected mix revision, and the piano, theory, and synthesis I am learning to widen what my ear can ask for. On *By the Numbers*, I can vouch for the editorial form, the questions, and the verification machinery standing between a draft and the audience.

## What I am still figuring out

**Where my taste ends and the tool's defaults begin.** On the album, my ear catches anything obviously bad, yet I still do not always know when a part sounds good merely because it sits comfortably inside what the tool makes effortless. Learning theory and synthesis narrows that blind spot slowly, not overnight.

**Catching deep domain subtleties before a second pass.** Out-of-band Python catches arithmetic errors reliably, and Playwright catches broken layouts every time. Yet the second-round catches (Grim Trigger at `0.50` versus Tit for Tat at `2/3`, or Mast's movers versus vacancies) were conceptual, not arithmetic. No disclaimer fixes a subtle conceptual miss once it gets quoted out of context, so I am still working out how to surface those systematically before hitting publish.

**Whether audiences will care once everything is assumed AI-assisted.** One commenter predicted a near future where audiences assume everything touched AI and judge purely on whether the end result holds up. For technical explainers, I suspect the opposite: as cheap AI prose floods the web, visible verification machinery and a public corrections log will become the only reason anyone trusts a page at all.

---

I still sit between two opposite workflows: an album where my ear verifies mechanics I am still learning, and thirty-six field guides where my process generates claims I cannot verify from memory alone. Neither project is slop simply because AI participated, and neither is trustworthy simply because I directed it. Creation got cheap almost overnight. The work I can actually vouch for is the verifier I put in front of the audience.
