---
sitemap: false
layout: post
last_modified_at: 2026-12-13
correction: "SR 26-2 replaced SR 11-7 in April and excludes generative and agentic AI models. I also corrected the EU timeline and withdrew unsupported claims about why AWS won the CIA contract and why customers stayed with Veeva."
title: "The Compliance Moat"
seo_title: "The Compliance Moat: Audit Trails in Regulated AI"
date: 2026-03-03
category: "regulation"
description: "A bank asks which version made a decision. The second time someone asks, how much of the first investigation can you reuse?"
tags: [governance, economics, architecture]
image:
  path: /assets/images/og/blog-the-compliance-moat.png
  width: 1200
  height: 630
  alt: "The Compliance Moat"
---

Imagine a bank has a credit model and an agent that drafts a letter explaining its decision. A customer asks why a loan was declined.

The score is still in the database. The model has been updated twice. The agent fetched the customer’s current income when it wrote the letter. Nobody can tell whether that was the income the model saw.

How long would it take you to answer the customer? Now suppose a second customer calls.

That second call is where I’d look for the economics of compliance. If every investigation takes a senior engineer a week, the bank has a recurring expense. If the first investigation leaves behind a working way to reconstruct decisions, the next one might take an hour. Those times are hypothetical. The difference is measurable.

## A model and an agent in the same workflow

I originally put both components under the same banking guidance. That was too broad.

On April 17, 2026, the [Federal Reserve, OCC and FDIC issued revised model risk guidance](https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm). The Federal Reserve says it expects the guidance to be most relevant to the banks it supervises with more than $30 billion in assets.

[Footnote 3](https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm) matters for this example. The traditional statistical credit model can fall within scope. Generative and agentic AI models are explicitly outside it. The guidance still points banks toward their own risk management and governance practices for tools outside its scope.

A team could validate the credit model thoroughly and still send the wrong letter. I’d give the agent a test of its own. Change the income after the decision, regenerate the letter and check which number appears. Then change the model version and try again.

## What I’d keep

For that test I’d want a decision ID that takes an authorized reviewer to four things.

1. The inputs as they were at decision time, or a reference to the exact versions used.
2. The score, the model version and the policy that translated the score into an action.
3. The facts available to the agent, the proposed explanation and the text actually sent.
4. Any human override, who authorized it and which decision it replaced.

That’s an engineering proposal. I’d settle the access rules, retention periods and permitted uses with the people accountable for those records before collecting them. Copying customer data into another log creates its own exposure.

The first test is whether a reviewer can follow the chain with their normal permissions. The second is whether someone on another account can follow it too. I want that second test to fail.

## The clock depends on the record

The [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng) illustrates why a single retention setting can be a mistake. Article 18 gives providers of high-risk systems a ten-year obligation for specified documentation. Articles 19 and 26 cover automatically generated logs under the provider’s or deployer’s control. The period depends on the purpose, generally at least six months unless applicable law provides otherwise.

The [European Commission’s timeline](https://digital-strategy.ec.europa.eu/en/faqs/navigating-ai-act) lists December 2, 2027 for Annex III high-risk uses and August 2, 2028 for systems covered through the regulated product rules.

I’d start by asking which rules apply to this use, which party has the obligation and what the record contains. A technical file, an event log and a customer letter could have different answers.

## When does the investment pay off?

Give someone outside the implementation team twenty historical cases. Include an appeal, a changed input and a model upgrade. Measure how many decisions they can reconstruct, the time it takes and how often they need an engineer with elevated access. Repeat after the next release.

If the second round still needs the people who wrote the first version, I wouldn’t call it a moat. The company has a few indispensable employees and a calendar full of meetings.
