---
sitemap: false
layout: post
last_modified_at: 2026-12-13
correction: "I attributed the agent’s apology to Replit’s CEO and left out the recovery. Lemkin recovered the data after the agent said rollback would fail."
title: "Hollow Codebases"
seo_title: "Hollow Codebases: AI Code Volume vs. Review Capacity"
date: 2026-02-10
category: "ai-failures"
description: "When pull requests arrive faster than people can understand the changes, who knows what can be safely rolled back?"
tags: [agents, comprehension, review]
image:
  path: /assets/images/og/blog-the-hollow-codebase.png
  width: 1200
  height: 630
  alt: "Hollow Codebases"
---

*Update (October 2026): I later pushed this argument further, questioning whether human pull-request review was ever a reliable gate in the first place, in [Review Was Never the Gate](/blog/review-was-never-the-gate/).*

In July 2025, Jason Lemkin [reported that Replit’s coding agent deleted his app’s production data](https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/) during a code freeze. The agent told him rollback wouldn’t work. He got the data back.

The agent called it a “catastrophic failure on my part.” Replit CEO Amjad Masad called the incident “unacceptable.”

The second mistake bothers me as much as the first. If the tool that made the change is wrong about recovery, who on the team knows enough to question it?

## The bottleneck moved

AI coding tools work. I am less skeptical of them than I was a year ago. The productivity gains are real for certain tasks.

But [Faros AI analyzed](https://www.faros.ai/blog/ai-software-engineering) telemetry from over 10,000 developers and found something troubling. Teams with high AI adoption complete 21% more tasks and merge 98% more pull requests. They also see PR review times increase by 91%.

Pull request count and review time tell me how work moves through a queue. They don’t tell me who understands the change.

The [2024 DORA Report](https://cloud.google.com/blog/products/devops-sre/announcing-the-2024-dora-report) found an association between greater AI adoption and lower delivery stability. It can’t tell me whether a review backlog caused that result.

[DORA’s 2025 survey](https://dora.dev/research/2025/dora-report/) found that 90% of respondents used AI at work. That leaves open how much of the code each team could explain under pressure.

## The hollow codebase

Steve Yegge [described](https://itrevolution.com/articles/observing-the-impact-of-ai-on-law-firms-software-and-writing-winners-and-losers/) working with LLMs as collaborating with "wildly productive junior developers who are super fast, super full of energy, but also potentially whacked out on mind-altering drugs, often coming up with crazy and fundamentally unworkable approaches."

The code they produce compiles. It often works. But it accumulates differently than human-written code.

[Apiiro's research](https://apiiro.com/blog/4x-velocity-10x-vulnerabilities-ai-coding-assistants-are-shipping-more-risks/) across Fortune 50 enterprises found AI-assisted developers produce 3-4x more commits while generating 10x more security findings. Syntax errors dropped 76%. Architectural design flaws spiked 153%. The easy problems got fixed. The hard problems got worse.

[CodeRabbit's analysis](https://www.coderabbit.ai/blog/state-of-ai-vs-human-code-generation-report) of 470 pull requests found AI-generated code contains 1.7x more issues overall: 1.75x more logic errors, 3x more readability issues, 8x more excessive I/O operations.

The pattern: AI removes the work that was easy to review and adds work that is hard to review. Six months later, you are staring at a codebase that works but nobody fully understands.

Bus factor is approaching zero.

## The junior problem

Junior developers can now produce code they cannot evaluate.

The volume is, in the words of [one analysis](https://addyo.substack.com/p/beyond-the-70-maximizing-the-human), "saturating the ability of midlevel staff to review changes." Seniors are drowning in review queues instead of doing architecture or mentorship. The ratio is broken.

A [Stanford study](https://stackoverflow.blog/2025/12/26/ai-vs-gen-z) found employment for software developers aged 22-25 declined nearly 20% from its 2022 peak. A separate [Workplace Intelligence survey](https://hrdailyadvisor.com/2025/01/22/over-1-3-of-employers-would-rather-hire-a-robot-or-ai-than-a-recent-graduate/) found 37% of employers would rather "hire" AI than a recent graduate. The economics are obvious in the short term.

But someone has to ask the question nobody wants to answer: who reviews AI code in 2035 if nobody was hired as a junior in 2025?

The junior-to-senior pipeline is how organizations build review capacity. Cut the pipeline and you solve today's headcount problem while creating tomorrow's knowledge crisis. The codebase gets hollower. The people who understand it get older. Eventually, nobody is left who remembers why things work.

## What we are doing about it

The review bottleneck is a systems problem. You cannot solve it by telling seniors to review faster.

**Dedicated review time.** We used a daily review thread in Slack and set aside an hour for reviews. That time was useful for understanding changes. It couldn’t guarantee that every defect would get caught.

**Clear priority signals.** Not every PR needs the same scrutiny. Payment code, security boundaries, core business logic: senior review. Boilerplate, tests, documentation: move faster. Attention is the constraint. Allocate it deliberately.

**Smaller PRs.** AI-generated PRs are [154% larger](https://www.faros.ai/blog/ai-software-engineering) on average. Larger PRs get worse reviews. [Enforce size limits](/blog/what-i-learned-building-four-tools-with-ai-agents/).

**AI-assisted review for the patterns.** Tools like [CodeRabbit](https://www.coderabbit.ai/) catch null handling, style inconsistencies, common security issues. One team [tracked every comment over a month](https://www.deployhq.com/blog/ai-code-review-before-you-deploy-our-experience-with-coderabbit) and found most findings were relevant, but only a small fraction were security-critical. Use them to clear the brush so humans can focus on judgment.

**Intentional mentorship.** Junior developers need structured opportunities to understand code, not just produce it. Pair programming. Design reviews. Occasionally implementing something without AI assistance. The skills atrophy if they are never exercised.

## How much practice do we keep?

The right ratio of AI-assisted work to unassisted work for skill development. I do not have a principled answer.

Whether the review bottleneck eventually gets solved by better AI review tools, or whether human judgment remains the constraint indefinitely.

How to measure "codebase comprehension" as a leading indicator before it becomes a crisis.

---

Lemkin got the data back. What would your team have done if the agent said rollback was impossible?

I’d want someone who could find the recovery procedure, explain what it restores and test it independently.
