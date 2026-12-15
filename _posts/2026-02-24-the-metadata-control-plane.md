---
layout: post
last_modified_at: 2026-12-13
correction: "I treated every AI output as a regulated communication and FINRA monitoring examples as blanket requirements. I also confused years of known vulnerability with the period of unauthorized changes."
title: "Metadata as Control Plane"
seo_title: "Metadata as Control Plane: Lineage and AI Governance"
date: 2026-02-24
category: "regulation"
description: "Two Sigma’s model controls failed to catch unauthorized changes for nearly two years. What can your team reconstruct from its records?"
tags: [governance, data, architecture]
image:
  path: /assets/images/og/blog-the-metadata-control-plane.png
  width: 1200
  height: 630
  alt: "Metadata as Control Plane"
---

In January 2025, [Two Sigma Investments and Two Sigma Advisers agreed to pay $90 million in civil penalties](https://www.sec.gov/newsroom/press-releases/2025-15) to settle SEC charges, without admitting or denying the findings. The SEC said an employee made unauthorized changes to live trading models from November 2021 through August 2023.

According to the [SEC order](https://www.sec.gov/files/litigation/admin/2025/34-102207.pdf), some funds and accounts outperformed by more than $400 million and others underperformed by about $165 million. Two Sigma voluntarily repaid affected funds and accounts about $165 million.

There are two clocks here. Employees had identified vulnerabilities by March 2019, and the SEC says the firm failed to address them adequately until October 2023. The unauthorized changes went undetected for about 21 months.

## What regulators are actually asking

The [SEC’s 2024 recordkeeping cases](https://www.sec.gov/newsroom/press-releases/2024-98) involved failures to preserve particular business communications. Whether a client message must be preserved depends on the firm, the business and the applicable rule. The fact that a model generated text does not settle that question.

[FINRA’s 2026 report](https://www.finra.org/rules-guidance/guidance/reports/2026-finra-annual-regulatory-oversight-report/gen-ai) discusses prompt logs, version tracking and human review as possible monitoring practices. The practical test is straightforward: if a client disputes a message, can we recover the text actually delivered and identify who approved it?

## What the metadata layer has to do

Metadata only acts as a control plane when it is wired into runtime enforcement rather than sitting in a passive catalog nobody checks. In practice that means three jobs:

- **Lineage:** knowing which tables, transformations, and model versions fed a given output, so when a source changes or an output looks wrong, you can trace it backward without guessing.
- **Policy enforcement at query time:** classification tags (PII vs. public, production vs. staging) that the query layer or agent harness actually checks *before* executing, not after an incident.
- **Audit records and data contracts:** logs that record what a system sent a customer, on which date, from which model version, and under whose authorization, paired with contracts that state schema, ownership, and update expectations.

## How much you actually need

The obvious objection is overhead. The right level depends on blast radius rather than company size: what actually happens if a model queries data it shouldn't, or sends a customer an output you can't reconstruct?

For most teams, the minimum is a model registry with named owners, classification tags enforced on sensitive tables, and audit logs for customer-facing outputs. For regulated deployments, lineage, access controls, and logs have to survive external examination.

## Who pays for the record?

For regulated industries the ROI is straightforward. For everyone else it is genuinely hard. The investment is front-loaded and the payoff is counterfactual: nobody celebrates the production problem that a classification tag blocked at 2am on a Tuesday.

A startup with two engineers and one model does not need heavy governance machinery. A company running a dozen production models against customer data probably does, and the crossover point is usually invisible until you are already inside the incident. That makes it a hard organizational sell, and I do not have a clean way to prove the value before the incident proves it for you.

For Two Sigma, the vulnerability was known for years and the unauthorized changes ran undetected for about 21 months. The first thing worth checking in any system is who owns each clock.
