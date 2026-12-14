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

There are two clocks here. Employees had identified vulnerabilities by March 2019. The SEC says the firm failed to address them adequately until October 2023. The unauthorized changes went undetected for about 21 months.

Every complex system that operates at scale has a control plane. TCP/IP has BGP and routing tables: the control plane decides where packets go, the data plane moves them. Kubernetes has etcd and the scheduler: the control plane decides where pods run, the data plane runs them. Power grids have SCADA: the control plane monitors load and adjusts dispatch, the data plane delivers electricity.

The control plane is what makes the data plane governable. Without it, you can operate. You cannot observe, correct, or defend what you are operating.

AI systems are being deployed without one.

## What regulators have already decided

The [SEC’s 2024 recordkeeping cases](https://www.sec.gov/newsroom/press-releases/2024-98) involved failures to preserve particular business communications. Whether a client message must be preserved depends on the firm, the business and the applicable rule. The fact that a model generated text does not settle that question.

[FINRA’s 2026 report](https://www.finra.org/rules-guidance/guidance/reports/2026-finra-annual-regulatory-oversight-report/gen-ai) discusses prompt logs, version tracking and human review as possible monitoring practices. I’d start with one concrete question. If a client disputes a message, can we recover the text actually delivered and identify who approved it?

## What a control plane actually does

A metadata control plane gives you three capabilities that governance requires: the ability to see, the ability to stop, and the ability to prove.

**See.** Lineage tracking shows where data came from, which transformations touched it, and which models consumed it. When a source system changes, you know which downstream models are affected before the incident ticket arrives. When an output looks wrong, you trace it back to the input that caused it. Without lineage, you are operating blind.

**Stop.** Classification tags enforce the boundaries your regulators assume exist. A model requesting access to PII-tagged data must satisfy the attached policies before the query executes. A query touching production tables triggers different guardrails than a query touching test tables. An AI assistant asked to clean up test data cannot touch production tables because the metadata makes the distinction visible before the action executes, not after.

**Prove.** Audit logs answer the question regulators actually ask: what did your system tell this client, on this date, using which model version, acting on whose authorization? Data contracts document what data means before it enters a model: schema, ownership, quality expectations, update frequency. Without contracts, agents consume data they do not understand and produce outputs nobody can trace.

## What happens without it

On August 1, 2012, Knight Capital’s trading system activated dormant code after a deployment missed a server. [The SEC’s order](https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf) records over four million executions in 154 stocks in about 45 minutes and losses of more than $460 million.

Knight’s system had sent 97 error emails before the market opened. Could the person receiving one connect it to the deployed version and stop the rollout?

Logging an event and getting it to someone who can act are separate jobs.

## How much you actually need

The obvious objection is that this is expensive overhead. The answer depends on blast radius, not company size: what happens when your AI acts without governance?

Start there. If a classification tag fails to fire and a model queries data it should not, what is the consequence? If an audit log is missing and a regulator asks what the system told a client on a specific date, can you answer? If you cannot answer those questions, you do not know what level of control plane you need.

For most teams, the minimum is a model registry with documented ownership, classification tags on sensitive data, and audit logs for any output that reaches a customer. That is achievable in days and sufficient until the blast radius grows.

For regulated deployments, every component above needs to survive examination: lineage that a regulator can follow, access controls that a lawyer can audit, logs that answer the precise questions examiners ask. The rigor is not optional when the blast radius includes fines, liability, or patient outcomes.

The question is not whether you need metadata infrastructure. It is whether you understand your blast radius before or after your first ungovernable incident.

## Who pays for the record?

The ROI calculation for regulated industries is straightforward. For everyone else it is genuinely hard. The investment is real and front-loaded. The payoff is counterfactual: nobody knows what incidents did not happen, and nobody celebrates the production problem that a classification tag blocked at 2am on a Tuesday.

The harder question is when you cross the threshold. A startup with two engineers and one model does not need SCADA. A company with a dozen models running in production serving real customers probably does, but the transition point is invisible until you are past it. By the time you feel the need for a control plane, you are usually inside the incident that would have required one.

The companies that get this right seem to share one trait: they treat metadata infrastructure as foundational rather than retroactive. They build it before they need it, which means they build it before they can prove they need it. That is a hard organizational sell. I do not have a clean answer for how to make the case before the incident makes it for you.

---

For Two Sigma the vulnerability was known for years. The unauthorized changes went undetected for about 21 months. I’d ask who owns each clock.

The metadata layer is your AI control plane. Build it before the incident that proves you needed it.
