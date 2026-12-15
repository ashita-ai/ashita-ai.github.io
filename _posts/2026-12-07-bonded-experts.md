---
sitemap: false
layout: post
last_modified_at: 2026-12-13
correction: "I conflated surety, liability coverage and compensation. I also cited consumer terms for a business API comparison. The example now states the obligation and who would owe it."
title: "Bonded Experts"
seo_title: "Bonded Experts: Surety Bonds and Liability for AI Systems"
date: 2026-12-07
category: "architecture"
description: "If an agent pays a supplier twice, who has to put the money back? A proposal for making a narrow automation guarantee worth something."
series: "second-place"
tags: [agents, governance, reversibility, architecture]
image:
  path: /assets/images/og/blog-bonded-experts.png
  width: 1200
  height: 630
  alt: "Bonded Experts"
related_guides:
  - slug: randomness
    title: "Randomness by the Numbers"
    prompt: "Compare heavy-tailed loss distributions against bell curves and see when averages break down."
---

Suppose an accounts payable agent pays a supplier twice. The second transfer settles. The vendor rolls back the software before lunch.

The customer is still out the money.

I’ve spent months [writing about reversibility](/blog/reversibility-as-default/). A deployment has a previous version. A payment has a counterparty. I want to know who takes the call when the counterparty doesn’t answer.

## Put one promise in the contract

Imagine a company selling an automated payment service. It promises that, for an invoice with a stable customer-supplied ID, it will submit at most one payment instruction within a stated period. The customer has to reuse the same ID on retries. Both parties can inspect the signed receipts.

What would make that promise valuable? I’d ask the provider to commit to investigating duplicate instructions within a day and reimbursing a verified duplicate up to a stated limit. Those are proposed terms. They would have to be negotiated, priced and enforced.

Now suppose the provider itself fails. That’s where I get interested in surety.

## Three different checks

A **performance bond** can back an obligation the provider owes the customer. The provider is the principal, the customer is the obligee and a surety stands behind the specified performance. What happens on default depends on the bond. Read the [SBA’s description of contract bonds](https://www.sba.gov/loans/additional-funding-opportunities/surety-bonds/). It also explains why the provider’s credit, capacity and character matter.

**Liability insurance** addresses covered claims under the policy, subject to its limits and exclusions. Whether anyone owes money after a particular incident depends on the facts and the agreement. A dollar figure on an insurance announcement tells the customer very little about their duplicate invoice.

**Compensation** is what finally reaches the customer. A refund from the supplier, reimbursement by the vendor and a remedy under a bond are separate paths. None gives the customer back the payroll run they missed while waiting.

For a business using an API, start with the agreement that actually covers that product, such as the [OpenAI Services Agreement](https://openai.com/policies/services-agreement/) or [Anthropic’s Commercial Terms](https://www.anthropic.com/legal/commercial-terms). I’d be wary of inferring every vendor’s liability from a warranty disclaimer.

## What I would show an underwriter

Give me a hundred retries, including a crash after the bank accepted a transfer but before our worker recorded the receipt. Give me a reconciliation report and one claim I can follow from the original instruction to the customer getting paid back.

Then let me change the invoice identifier. If the agent invents a new ID for the same bill, our service could keep its narrow promise and the customer could still pay twice. That’s the exclusion I’d want in the demo.

The same mistake could hit thousands of customers after one model update. I don’t know what it would cost to back a promise across that much correlated exposure. I’d start with one workflow, a cap and a way for both sides to establish what happened.

When I say *bonded expert*, that’s the product I’m imagining. I’d like the party selling the automation to tell me which mistake it’s willing to pay for.
