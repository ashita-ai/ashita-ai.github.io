---
sitemap: false
layout: post
last_modified_at: 2026-12-13
correction: "I said METR split developers into two groups. It randomized issues, with developers working under both conditions."
title: "The Build Is Not the Hard Part"
seo_title: "The Build Is Not the Hard Part: AI Coding Productivity"
date: 2026-02-05
category: "architecture"
description: "Experienced developers using AI thought they saved 20% of their time while taking 19% longer. AI cuts typing cost, not system design cost."
tags: [agents, production, architecture]
image:
  path: /assets/images/og/blog-the-build-is-not-the-hard-part.png
  width: 1200
  height: 630
  alt: "The Build Is Not the Hard Part"
---

[Nubank and Devin’s vendor](https://devin.ai/customers/nubank) reported an 8–12× efficiency improvement on an ETL migration. If you’re deciding whether to buy software or build it, that’s an enticing number.

The narrative writes itself: AI makes building cheaper. Custom development should finally beat buying off-the-shelf.

It will not.

## The perception gap

In [METR’s early 2025 study](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/), 16 experienced open-source developers contributed 246 issues from repositories they knew well. METR randomly assigned each issue to allow or disallow AI assistance. The same developers worked under both conditions.

Before starting, developers expected AI to reduce completion time by 24%. After finishing, they estimated a 20% saving. On average, issues where AI was allowed took 19% longer.

The sign was wrong even after they’d done the work.

Nubank’s migration and METR’s issues involved different teams, tools and tasks. One is a vendor case study and one a randomized experiment. I can’t use the difference to isolate the effect of task complexity.

I’d time the kind of work my team actually has to do.

## What the purchase decision changes

Say we need a billing system. A vendor demo makes me ask how it handles a cancellation halfway through a paid month. An internal prototype can get through the same meeting by showing the happy path.

Building is cheap. Building the right thing is hard.

The prototype can put the decision off for another sprint. A contract makes me ask who owns the exception and what happens if the answer changes.

AI tools make the construction cheaper. They do not make the decisions better. If anything, they make bad decisions faster. You can now build the wrong thing in weeks instead of months.

## What AI tools actually change

AI tools collapse the cost of routine work: migrations, boilerplate, greenfield projects, repetitive refactoring. Nubank's 8-12x efficiency gains came from exactly this kind of work.

They do not collapse the cost of understanding complex systems. The METR developers were slower because they had to verify AI outputs against institutional knowledge. The AI did not know why that config flag existed. Neither did the AI-assisted developer, but they had to figure it out anyway.

They do not make good decisions for you. AI tools do not tell you whether the feature should exist. They do not tell you whether the architecture will scale. They do not tell you whether anyone will use this. [The industry built the factory but forgot the design department](/blog/the-factory-without-a-design-department/).

And they do not help you reach production. [The pilot graveyard](/blog/the-ai-pilot-graveyard/) is full of systems that worked in development and died before deployment. AI tools accelerate development. They do not accelerate the organizational decisions required to ship.

## The real risk

The risk is not that AI makes building too expensive. The risk is that AI makes building too cheap.

When building is expensive, you are forced to prioritize. You cannot build everything, so you have to decide what matters. When building is cheap, you can build everything. And you will. And most of it will be wrong.

The discipline that came from scarcity (clear requirements, defined success criteria, commitment to production) does not automatically transfer to abundance. Teams that could barely ship one feature per quarter will use AI to ship five features per quarter, learn nothing five times faster, and wonder why success rates have not improved.

## Which tasks would I measure again?

The METR study troubles me because I cannot tell if it is a task selection problem or a verification problem. If AI tools create a confidence bubble where developers stop checking outputs properly, the productivity gains we are measuring elsewhere may be illusory.

---

The METR developers thought AI saved them 20%. It cost them 19%. The perception gap was 39 percentage points.

AI tools are real. The productivity gains on routine work are real. But on complex work, we may be measuring confidence instead of competence. The hard part of software was never typing. It was knowing whether what you typed was right.
