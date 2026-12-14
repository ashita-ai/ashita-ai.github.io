---
layout: post
last_modified_at: 2026-12-13
correction_summary: "I removed a chart that presented illustrative points as weather observations."
correction: "I removed illustrative points from a weather chart presented as observations. The study counted forecasts, not distinct days. The recorded outcomes cover only 141 decisions. I withdrew a claim that sampling multiple answers always wins. Consistent errors can survive that check."
title: "Confidence Is Not a Signal"
seo_title: "Confidence Is Not a Signal: Calibrating AI Agent Scores"
date: 2026-06-18
category: "architecture"
description: "My agents logged 2,804 decisions. Only 141 had outcomes. Why did the dashboard tell me their confidence was calibrated?"
tags: [evals, agents, review]
image:
  path: /assets/images/og/blog-confidence-is-not-a-signal.png
  width: 1200
  height: 630
  alt: "Confidence Is Not a Signal"
related_guides:
  - slug: randomness
    title: "Randomness by the Numbers"
    prompt: "Test small-sample uncertainty, prior updates, and why uncalibrated averages mislead."
---

I had 2,804 decisions in [Akashi](/projects/akashi/). Only 141 had a recorded outcome. The dashboard said `calibrated: true`.

For weeks I glanced at that flag and felt reassured.

In mid-June, 51 agents had contributed decisions. The median confidence was 0.80. More than three quarters of the scores landed between 0.70 and 0.90. I knew a surprising amount about how sure the agents sounded.

<figure style="margin: 2.5rem 0; text-align: center;">
<svg viewBox="0 0 660 340" width="100%" role="img" aria-label="Histogram of stated confidence across 2,804 agent decisions, clustered between 0.7 and 0.9" style="font-family: Inter, sans-serif;">
  <text x="80" y="24" font-size="15" font-weight="600" fill="#1a1a1a">2,804 decisions. One feeling.</text>
  <!-- y gridlines + labels -->
  <line x1="80" y1="300" x2="620" y2="300" stroke="#1a1a1a" stroke-width="1"/>
  <line x1="80" y1="180" x2="620" y2="180" stroke="#ddd" stroke-width="1"/>
  <line x1="80" y1="60"  x2="620" y2="60"  stroke="#ddd" stroke-width="1"/>
  <text x="72" y="304" font-size="11" fill="#666" text-anchor="end">0</text>
  <text x="72" y="184" font-size="11" fill="#666" text-anchor="end">600</text>
  <text x="72" y="64"  font-size="11" fill="#666" text-anchor="end">1,200</text>
  <!-- bars -->
  <rect x="97"  y="263" width="56" height="37"  fill="#2c4a6e" opacity="0.85"/>
  <rect x="187" y="299" width="56" height="1"   fill="#2c4a6e" opacity="0.85"/>
  <rect x="277" y="254" width="56" height="46"  fill="#2c4a6e" opacity="0.85"/>
  <rect x="367" y="114" width="56" height="186" fill="#2c4a6e" opacity="0.85"/>
  <rect x="457" y="61"  width="56" height="239" fill="#2c4a6e"/>
  <rect x="547" y="248" width="56" height="52"  fill="#2c4a6e" opacity="0.85"/>
  <!-- bar count labels -->
  <text x="125" y="257" font-size="12" fill="#444" text-anchor="middle">184</text>
  <text x="215" y="293" font-size="12" fill="#444" text-anchor="middle">5</text>
  <text x="305" y="248" font-size="12" fill="#444" text-anchor="middle">232</text>
  <text x="395" y="108" font-size="12" fill="#444" text-anchor="middle">929</text>
  <text x="485" y="55"  font-size="13" font-weight="600" fill="#2c4a6e" text-anchor="middle">1,196</text>
  <text x="575" y="242" font-size="12" fill="#444" text-anchor="middle">258</text>
  <!-- median line -->
  <line x1="440" y1="40" x2="440" y2="300" stroke="#a23" stroke-width="1" stroke-dasharray="4 3"/>
  <text x="446" y="48" font-size="11" fill="#a23">median 0.80</text>
  <!-- x labels -->
  <text x="80"  y="318" font-size="11" fill="#666" text-anchor="middle">0.4</text>
  <text x="170" y="318" font-size="11" fill="#666" text-anchor="middle">0.5</text>
  <text x="260" y="318" font-size="11" fill="#666" text-anchor="middle">0.6</text>
  <text x="350" y="318" font-size="11" fill="#666" text-anchor="middle">0.7</text>
  <text x="440" y="318" font-size="11" fill="#666" text-anchor="middle">0.8</text>
  <text x="530" y="318" font-size="11" fill="#666" text-anchor="middle">0.9</text>
  <text x="620" y="318" font-size="11" fill="#666" text-anchor="middle">1.0</text>
  <text x="350" y="336" font-size="12" fill="#666" text-anchor="middle">stated confidence</text>
</svg>
<figcaption style="font-size: 0.85rem; color: #666; max-width: 560px; margin: 0.4rem auto 0; text-align: left;">2,125 of 2,804 scores fell in the two bins from 0.70 up to 0.90. Outcomes were recorded for 141 decisions across all bins.</figcaption>
</figure>

Here’s the chart I wanted next. Of the calls scored around 0.80, how many held up? Even if the fraction came out near 80% among the decisions with results, who picked those 141? If I recorded outcomes mainly when something broke, a bigger sample collected the same way would give me a more precise answer to the wrong question.

## What would a useful 0.8 look like?

Suppose I give the same task to two agents. One replies with a probability from the model, the other writes “I’m 80% sure” at the end of a paragraph. Even if both numbers read 0.8, I’d keep them in separate columns. The prompt, the task and the procedure for obtaining the score all matter.

Consider a case where we can check the score directly. In a [study of precipitation forecasts in Chicago](https://nwafiles.nwas.org/digest/papers/1977/Vol02No2/1977v002no02-MurphyWinkler.pdf#page=2), Allan Murphy and Robert Winkler counted how often a forecast was followed by measurable precipitation.

| Forecast probability | Forecasts in this group | Measurable precipitation | Observed frequency |
| ---: | ---: | ---: | ---: |
| 30% | 1,574 | 449 | 28.5% |

The forecast is the unit. A single day can contribute more than one forecast. Divide 449 by 1,574 and you get a difference of about 1.5 percentage points from the stated probability. That tells you something about this group. It leaves the other probabilities open.

For my agents the equivalent test would start **before** the outcomes arrive. Pick a class of decisions with a deadline, define success and keep every eligible decision in the denominator. Report the unresolved cases alongside the fraction correct among the resolved ones.

There’s a useful way to see the cost of missing outcomes. Say ten decisions scored 0.8. Four worked, one failed and five were never checked. The observed fraction is exactly 80%. Across the whole group, the fraction could be as low as 40% or as high as 90%.

I want my agents’ numbers to earn that interpretation. I already had a place to record the outcome. I had barely used it.

## The number is moving into load-bearing positions

Engineering teams are wiring stated confidence into load-bearing gates: deciding whether an agent acts autonomously or asks a human, auto-approving outputs versus routing to review, and splitting traffic between cheap and expensive models.

That routing decision gives a number real authority. A useful check on the threshold would be a random audit of the high-confidence cases it lets through. Sampling only cases that reach a human hides precisely those mistakes.

What can I do while I’m still waiting on those outcomes?

In 2024, Oxford researchers [used semantic entropy](https://www.nature.com/articles/s41586-024-07421-0) to detect confabulations. Ask the same question several times and compare meanings. Scattered answers can be a reason to investigate. A model that learned the wrong answer can repeat it perfectly. Checking agreement and scoring a forecast against an observed result answer different questions.

## A forecast I can settle

Start with a decision that resolves tomorrow. Will this migration pass on a fresh copy of the database? Record a probability before the run, record the first result automatically, and keep timeouts visible. Compare the forecasts with a simple baseline that always predicts the historical pass rate.

Whether an architecture decision held up six months later takes a different kind of work. I’d like to see those decisions in their own column, with the empty cells left empty. The easiest change I can make to the dashboard is to print **141 of 2,804** next to the flag.

*What happened next.* [The August audit](/blog/the-detector-that-said-yes/) gave me a way to compare model judgments on the same cases. It also showed me how much a pair of models can leave unresolved.
