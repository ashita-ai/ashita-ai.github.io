---
sitemap: false
last_modified_at: 2026-12-13
correction: "The earlier essay counted three model transitions while naming only two. The booking example illustrates the training and serving problem without claiming that Airbnb retired each earlier model."
layout: post
title: "Building for Tomorrow"
seo_title: "Building for Tomorrow: Data Architecture That Outlasts AI"
date: 2026-03-10
category: "properties-series"
description: "What should a team keep when it replaces a model? Airbnb’s feature platform offers a test for the infrastructure worth carrying forward."
series: "the-properties-that-survive"
tags: [architecture, data, production]
image:
  path: /assets/images/og/blog-building-for-tomorrow.png
  width: 1200
  height: 630
  alt: "Building for Tomorrow"
---

Say you train a model on the number of bookings a guest made in the previous thirty days. Does the service making a prediction count cancellations the same way? Does the training job use only bookings it could have seen at prediction time?

That’s the problem behind [Chronon, the feature platform Airbnb open-sourced in 2024](https://medium.com/airbnb-engineering/chronon-airbnbs-ml-feature-platform-is-now-open-source-d9c4dba859e8). Training works over history. Serving needs a value right now. Engineers can define the feature once and use that definition in both places.

Tomorrow is uncertain. The models will change. The regulatory landscape will shift. The organizational failures will persist in new forms. The question is not how to predict the future. The question is what to build that survives regardless.

## What dies

Models change. So do the frameworks around them. The expensive mistake is letting a framework become the only place where the definition of a booking lives.

Take a retrieval system. When you change the embedding model you may have to rebuild the index. If you kept the documents and their revision history, that’s a batch job. If the index is the only copy, it’s a research project.

## The two traps

Most organizations fail the same way, in one of two directions.

The first is to build everything around the model that works today. A team can make impressive progress this way right up to the day it has to replace that model.

The second: they recognize that the landscape is changing too fast and do not commit to infrastructure at all. They use off-the-shelf tools, avoid architectural decisions, stay flexible. Flexibility without foundation is chaos. At scale, you cannot trace what went wrong, cannot answer a regulator who asks what your system told a customer on a specific date, cannot onboard a new model without rebuilding the data pipeline from scratch.

Both traps have the same outcome: when the paradigm shifts, you are starting over. The path between them is building infrastructure that embodies properties rather than implements patterns. Properties survive. Patterns become legacy.

## What survives

You can put a tree model or a neural network behind that booking feature. Either way, letting tomorrow’s cancellation slip into yesterday’s training data will make the evaluation lie.

Stripe faces a similar problem. The company [pins an API version](https://docs.stripe.com/api/versioning) so a change in how Stripe represents a payment needn’t force every merchant to change its code on the same day.

I’d ask four questions before trusting the booking count. Which events count? Can we find the source records? Who will notice if the definition changes? Can we recompute last month’s numbers if we got it wrong? [The next essay](/blog/the-properties-that-survive/) gives those questions names.

I have worked at enough places to know this from the wreckage. At Netflix, the data infrastructure that outlasted my tenure was not the clever streaming pipelines — it was the boring data quality checks and schema contracts that nobody wanted to write. At a startup that no longer exists, I watched a team rebuild their entire analytics stack three times in two years because they had optimized for a specific framework each time and never invested in the properties underneath. The framework changed. The data contracts, had they existed, would not have. The next posts take each property in turn.

## Can infrastructure outlive its assumptions?

Whether paradigm-independence is even possible. Maybe every infrastructure investment is a bet on a particular future, and the best you can do is bet wisely. Maybe the companies that seem paradigm-independent just got lucky: their bets happened to align with where the industry went.

How much of a team’s investment in AI would survive a change of model? I’d start by asking someone to rebuild yesterday’s input without calling yesterday’s model.

---

Whatever comes after the model, someone will still have to decide whether a canceled booking counts.
