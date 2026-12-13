---
layout: post
title: "Confidence Is Not a Signal"
seo_title: "Confidence Is Not a Signal: Calibrating AI Agent Scores"
date: 2026-06-18
category: "architecture"
description: "Stated certainty misled juries and now gets wired into AI workflows. Here is when confidence actually carries signal and how uncalibrated fleets fail."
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

On July 29, 1984, a man broke into Jennifer Thompson's apartment in Burlington, North Carolina, and raped her at knifepoint. During the assault she made herself memorize his face. Afterward she picked Ronald Cotton from a photo array, picked him again from a live lineup, and told two juries she was certain. Cotton served [more than ten years](https://www.innocenceproject.org/cases/ronald-cotton/) before DNA matched Bobbie Poole, a convict who had reportedly bragged about the crime and whom Thompson did not recognize at all.

Her confidence was total, and it was wrong. The jury treated that confidence as evidence about Cotton when it was only ever evidence about Thompson: how her memory felt, not who had been in the room.

Thompson is not an outlier. Of the first 375 people exonerated by DNA in the United States, [69% had been convicted at least in part on a mistaken eyewitness identification](https://innocenceproject.org/dna-exonerations-in-the-united-states/), more than any other single cause. For most of the twentieth century the law ran on a folk theorem that a confident witness is an accurate witness. Confidence and accuracy are different quantities. One is a feeling a speaker has about a claim; the other is a property of the world. Under the right conditions they move together. Without those conditions, reading one as a proxy for the other fails precisely when stakes are highest.

I spent the last few months building the machine version of that mistake, and I did not notice until my own tooling told on itself.

Most days I run a fleet of agents (coders, reviewers, investigators), and [a tool I keep](/projects/akashi/) records every consequential decision alongside the agent's stated confidence. In mid-June 2026, that log holds 2,804 decisions from 51 distinct agents. The confidence numbers barely move. The median is 0.80. More than three-quarters land between 0.70 and 0.90, regardless of the agent, the task, or whether the decision turned out to be right.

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
<figcaption style="font-size: 0.85rem; color: #666; max-width: 560px; margin: 0.4rem auto 0; text-align: left;">Stated confidence across 2,804 agent decisions in my own fleet. The distribution is a spike, not a spread, and for almost none of these decisions do I actually know the outcome.</figcaption>
</figure>

That chart is the distribution of a feeling, and it is *not* even proof the feeling is wrong. For almost none of those decisions do I know what happened. The tool has an outcome field, and it is mostly empty: barely five percent of the 2,804 decisions (141 of them) have a recorded result. Yet from that thin five percent, the tool kept reporting `calibrated: true`. For weeks I glanced at that flag and felt reassured.

It was Jennifer Thompson's jury in a config file: a confident summary resting on a sample too thin to support it, treated as evidence about the fleet when it was only evidence about the summary.

## The meter was built to read full

The 0.8 my agents nearly always emit is structurally untrustworthy, and the empirical record has only gotten sharper.

A [2025 study](https://arxiv.org/abs/2505.02151) of five models found they "overestimate the probability that their answer is correct between 20% and 60%." A uniform offset would be easy to subtract. The bias is not uniform: it "increases sharply" as the model becomes less sure it is right. Overconfidence peaks on the hard boundary cases you most want flagged.

This is not an unfixed bug. Post-training installs it. OpenAI's [GPT-4 technical report](https://arxiv.org/abs/2303.08774) noted that "the pre-trained model is highly calibrated (its predicted confidence in an answer generally matches the probability of being correct)," and that "after the post-training process, the calibration is reduced." The figure caption is blunter: "The post-training hurts calibration significantly." Alignment to human preference teaches a model to sound sure because humans reward assurance. The meter was trained to read full.

Extra thinking tokens do not fix it reliably either. A [June 2025 paper](https://arxiv.org/abs/2506.18183) on reasoning models found them "typically overconfident, with self-verbalized confidence estimates often greater than 85% particularly for incorrect responses." Deliberation did not surface doubt; it manufactured conviction. Meanwhile, a [NeurIPS 2025 paper](https://arxiv.org/abs/2505.14489) found reasoning models express confidence *better* than non-reasoning models in 33 of 36 settings, because extended deliberation lets them revise downward.

Both results can hold, and that is the problem. Whether "0.9" means anything depends on the model, the task, and the prompt in ways the number never discloses. A metric you cannot interpret without reading current research is not a signal.

## What it costs to read it as a signal

The bill is already showing up on invoices, some of which I have [catalogued before](/blog/the-cost-of-being-wrong/). Deloitte [refunded](https://www.cfodive.com/news/deloitte-refunds-60k-report-ai-errors-australian-government-accounting/803321/) the Australian government part of a A$440,000 contract over a report citing nonexistent academic papers and quoting a federal judge who never said the words. Courts through 2025 [sanctioned lawyers](https://coloradosun.com/2025/07/07/mike-lindell-attorneys-fined-artificial-intelligence/) for the same failure, including two fined $3,000 each in Colorado that July over fabricated case citations.

The sharpest example is customer-facing. In April 2025, Cursor's AI support bot [told users](https://fortune.com/article/customer-support-ai-cursor-went-rogue/) the editor "is designed to work with one device per subscription as a core security feature." No such policy existed. The bot stated the invention with the flat assurance of a published rule, and customers cancelled subscriptions before a human caught the error.

None of these fabrications were hedged. Nothing in the prose separated the invented claim from the true sentences beside it. Confident and wrong does not announce itself, which is why reading assurance as accuracy gets expensive fast.

## The exception that tells you the rule

Confidence is not always noise. Weather forecasting shows what has to be true for a confidence number to carry meaning.

When an American meteorologist gives a 30% chance of rain, it rains about 30% of the time. In a [1977 study](https://academic.oup.com/jrsssc/article/26/1/41/6953771) of 17,514 National Weather Service precipitation forecasts in Chicago over four years, days assigned a 30% probability saw rain 28.5% of the time. Across the full range, forecasts tracked the diagonal to within 2.8 percentage points.

<figure style="margin: 2.5rem 0; text-align: center;">
<svg viewBox="0 0 660 380" width="100%" role="img" aria-label="Reliability diagram: NWS precipitation forecast probability versus observed frequency of rain, points falling on the diagonal" style="font-family: Inter, sans-serif;">
  <text x="60" y="24" font-size="15" font-weight="600" fill="#1a1a1a">What a checked confidence number looks like</text>
  <!-- plot square -->
  <rect x="110" y="30" width="300" height="300" fill="none" stroke="#ccc" stroke-width="1"/>
  <!-- perfect-calibration diagonal -->
  <line x1="110" y1="330" x2="410" y2="30" stroke="#999" stroke-width="1.2" stroke-dasharray="5 4"/>
  <text x="312" y="120" font-size="11" fill="#999" transform="rotate(-45 312 120)">perfect calibration</text>
  <!-- illustrative points hugging the line -->
  <circle cx="125" cy="319" r="2.6" fill="#888"/>
  <circle cx="140" cy="306" r="2.6" fill="#888"/>
  <circle cx="170" cy="276" r="2.6" fill="#888"/>
  <circle cx="230" cy="216" r="2.6" fill="#888"/>
  <circle cx="260" cy="189" r="2.6" fill="#888"/>
  <circle cx="290" cy="162" r="2.6" fill="#888"/>
  <circle cx="320" cy="132" r="2.6" fill="#888"/>
  <circle cx="350" cy="105" r="2.6" fill="#888"/>
  <circle cx="380" cy="75"  r="2.6" fill="#888"/>
  <!-- verified point: forecast 30 -> observed 28.5 -->
  <circle cx="200" cy="245" r="5" fill="#2c4a6e"/>
  <line x1="205" y1="243" x2="432" y2="212" stroke="#2c4a6e" stroke-width="0.8"/>
  <text x="436" y="206" font-size="12" fill="#2c4a6e" font-weight="600">Forecasters said 30%.</text>
  <text x="436" y="222" font-size="12" fill="#2c4a6e">It rained 28.5% of the time</text>
  <text x="436" y="238" font-size="11" fill="#666">(449 rainy days out of 1,574).</text>
  <!-- axes ticks -->
  <text x="110" y="348" font-size="11" fill="#666" text-anchor="middle">0</text>
  <text x="260" y="348" font-size="11" fill="#666" text-anchor="middle">50</text>
  <text x="410" y="348" font-size="11" fill="#666" text-anchor="middle">100</text>
  <text x="260" y="366" font-size="12" fill="#666" text-anchor="middle">forecast probability of rain (%)</text>
  <text x="102" y="334" font-size="11" fill="#666" text-anchor="end">0</text>
  <text x="102" y="184" font-size="11" fill="#666" text-anchor="end">50</text>
  <text x="102" y="34"  font-size="11" fill="#666" text-anchor="end">100</text>
  <text x="40" y="180" font-size="12" fill="#666" text-anchor="middle" transform="rotate(-90 40 180)">it actually rained (%)</text>
</svg>
<figcaption style="font-size: 0.85rem; color: #666; max-width: 560px; margin: 0.4rem auto 0; text-align: left;">U.S. National Weather Service precipitation forecasts, Chicago, 1972–76 (17,514 forecasts). The dots fall on the diagonal: stated probability matched reality to within 2.8 points. This is what a confidence number looks like after decades of being scored against outcomes. Murphy &amp; Winkler (1977).</figcaption>
</figure>

Forecasters are not calibrated because they are humbler or because rain is easier to judge than code. They are calibrated because every forecast is scored against reality the next day, every day, for decades. Since 1950 the discipline has used the Brier score, which decomposes to isolate calibration specifically. A forecaster who says 70% and hits half the time gets that error handed back as a number to answer for. Calibration is not a personal trait. It is the residue of a feedback loop.

Confidence becomes a signal only inside a system that scores it against outcomes and feeds the score back. Weather built the loop. Courts did not, so witness confidence drifted free of accuracy until DNA supplied an answer key. An LLM ships with no loop: a single forward pass with nothing on the other side. My fleet had the outcome field, left it empty, and handed its unscored summary back to me as reassurance.

## The number is moving into load-bearing positions

Engineering teams are wiring stated confidence into load-bearing gates: deciding whether an agent acts autonomously or asks a human, auto-approving outputs versus routing to review, and splitting traffic between cheap and expensive models.

Every one of those designs treats the scalar like a meteorologist's 30%, when under the hood it is an eyewitness's certainty: unscored, training-inflated, and largest where it should be smallest. A gate keyed to that number does not fail randomly. It passes the confident-and-wrong cases through, because confident-and-wrong is what the model produces most reliably. A gate that clears the failures it was built to catch soon teaches operators to ignore its verdicts altogether, pushing [alert fatigue](/blog/the-alarm-budget/) down into the confidence score itself.

The fix is not "trust the number less." A scalar you distrust is still a scalar in the loop. Stop asking the model how it feels and measure something outside the feeling: *disagreement across samples*.

In 2024, Oxford researchers [published a method](https://www.nature.com/articles/s41586-024-07421-0) in *Nature* for catching confabulations using the semantic spread of multiple answers rather than any single answer's stated confidence. You can run this today: sample the same prompt three or five times, cluster the responses by meaning, and gate on agreement instead of the lone scalar the model volunteers. Unlike self-reported confidence, sample spread fails honestly. It scatters when the model is lost. It is a poor man's Brier score at inference time, and it beats the free number every time.

## What I am still figuring out

**Whether confidence is a signal at the first, uncontaminated pass.** Modern eyewitness research does not treat confidence as worthless. [Wixted and Wells argued in 2017](https://journals.sagepub.com/doi/10.1177/1529100616686966) that under pristine conditions (an initial identification, a fair lineup, no suggestive feedback), a high-confidence eyewitness ID is remarkably accurate. Confidence carries real signal on first measurement and bleeds it afterward: a single confirming remark from an officer ("good, that's the one") inflates remembered confidence by close to a full standard deviation while doing nothing for accuracy. I do not know whether agent confidence has a pristine moment. Maybe the usable number lives on the first clean forward pass, before retries, leading follow-ups, and self-critique contaminate it. If so, asking models to revise and re-rate themselves is the officer leaning over the lineup.

**Whether I can even build the loop.** My fleet is uncalibrated because [scoring a decision against its outcome is expensive](/blog/the-cost-of-doubt/) and often ambiguous. A weather forecast resolves tomorrow. Whether an architectural call was right may not be knowable for months, if ever, and may have no clean ground truth. I can build a Brier loop for decisions that resolve cleanly. I do not yet know what to do about the ones that do not, which are also the ones where stated confidence does the most unearned work.

---

Ronald Cotton and Jennifer Thompson later became friends and spent years explaining that she was neither lying nor careless. She was certain in good faith, and certainty was the wrong instrument. Sincerity is not accuracy, and a reliable process checks one against the other instead of treating the first as a proxy for the second.

A model returning 0.9 is sincere in the same way, reporting as faithfully as its training allows how a claim feels from the inside. The mistake belongs to whoever reads that number as if it came from a calibrated meter, when almost none of these meters, mine included until recently, have ever been checked against the world. Confidence is not a signal. It is a feeling with a decimal point, and it becomes a signal only when something keeps score.
