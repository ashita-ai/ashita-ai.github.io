---
layout: post
title: "Bonded Experts"
date: 2026-12-07
category: "architecture"
description: "We already operate life-and-death machines we do not independently understand. What makes that responsible is bounded scope, accountability, and reversibility. Deploying no-warranty general models breaks that contract, and fixing it shifts value straight to external validation."
series: "second-place"
tags: [agents, governance, reversibility, architecture]
---

How well does an MRI technician understand the superconducting magnets or embedded radio-frequency firmware inside a multi-million-dollar scanner? Not deeply, and they do not need to. They know the operating envelope, the safety checklist, and when to hit stop, while the manufacturer, hospital, and regulators carry the engineering and legal liability underneath.

We already operate high-stakes machines we do not independently understand every day. Doctors, lawyers, pilots, and database administrators all make decisions inside systems too deep for one person to audit, and they still cause real damage. Society never solved that through total comprehension or zero failure. We solved it through bounded expertise, reversibility, and the fact that you can blame somebody.

There is a real catch in that analogy, though. An MRI technician is not building the scanner; somewhere down the chain, an engineer at the manufacturer understands the magnet. With AI-generated software or frontier model weights, there may be nobody at the bottom of the stack.

## Experimentation, mythology, and accountability

When humans hit the edge of understanding, we only ever reach for two tools: mythology or experimentation.

In 1884, [William Stewart Halsted](https://pmc.ncbi.nlm.nih.gov/articles/PMC7828946/), one of the four founding physicians of Johns Hopkins Hospital who later built North America's first surgical residency and [introduced rubber surgical gloves](https://pmc.ncbi.nlm.nih.gov/articles/PMC2943454/) to the operating room, pioneered [nerve-block anesthesia](https://pmc.ncbi.nlm.nih.gov/articles/PMC11610913/) by injecting cocaine into himself and his colleagues. It was a real medical breakthrough, and it left him and several partners with lifelong addictions because 1884 medicine ran on self-experimentation and fables rather than blinded trials or dosage envelopes.

Modern medicine did not wait for perfect theory at the bottom of the stack to fix that. Psychiatrists have used [lithium](https://pmc.ncbi.nlm.nih.gov/articles/PMC12030015/) for bipolar disorder since 1949, and turned a toxic salt into a standard treatment even though its exact molecular mechanism is still not fully understood more than seventy-five years later. What makes operating an opaque mechanism responsible is experimental discipline (clinical trials, tight dosage bounds, blood-level monitoring) paired with real accountability.

In software, most AI deployment is still sitting in 1884. Engineers like to treat "understanding" as a purely technical property, when a huge share of our trust in complex systems rests on skin in the game. When a structural engineer stamps a bridge drawing or a physician signs an order, they carry personal, financial, and legal exposure. We rely on the fact that we can hold them accountable to make them extra, extra careful on the parts the rest of us cannot inspect.

Current AI deployment breaks that contract completely.

Every major foundation model ships behind an "as-is, no warranty" disclaimer, handles effectively infinite input cardinality, and takes zero financial liability when it invents a statute, drops a table, or misses a subtle security edge case. We are taking general-purpose, unaccountable software and dropping it into roles that previously belonged to licensed specialists.

To adopt AI in a meaningful way for high-stakes work, accountability and risk have to shift onto the system and its provider. That will probably not happen at the general-purpose chatbot layer. You cannot actuarially price a twenty-dollar-a-month API that answers questions about tax law, Postgres locking, and pediatric dosing in the same text box. The cardinality is too wide.

The path forward looks much more like **bonded expert systems**: narrower, domain-bounded models and agent harnesses whose operating envelope is tight enough that an insurer or provider can actually stand behind the output.

Early versions of this model already exist. Waymo does not sell an "as-is" driving API; it owns the full operating envelope and carries commercial auto liability whenever its driver is engaged, backed by [Swiss Re claims data](https://waymo.com/blog/2024/12/new-swiss-re-study-waymo/) across 25.3 million autonomous miles showing an 88% reduction in property-damage claims and a 92% reduction in bodily-injury claims against human drivers.

In software, insurers are starting to underwrite bounded deployments after technical due diligence. Lloyd's-backed [Armilla AI](https://www.armilla.ai/resources/armilla-ai-expands-lloyds-backed-ai-liability-limits-to-25m) expanded standalone AI liability coverage to $25 million in January 2026 for generative models and autonomous agents, alongside [Munich Re's performance guarantees](https://www.munichre.com/en/solutions/for-industry-clients/insure-ai.html).

Notice what Waymo's 25.3-million-mile benchmark gets right that casual AI evaluation misses. In poker, Annie Duke (*Thinking in Bets*, 2018) calls the trap of judging a decision from one single outcome "resulting." A sound decision can still hit bad luck, and a reckless hallucination can get lucky. Bonded experts cannot be graded by one lucky run or one freak failure; they have to be underwritten on calibration across a large distribution of decisions, backed by hard process invariants.

Can we build narrow expert AI systems that are as safe as human specialists, wrapped in reversibility so mistakes do not become fatal? Yes. Do they need to be bounded, accountable expert systems rather than unaccountable generalists? Yes, they do.

## Why models cannot grade their own homework

Once a provider has to bond and insure an expert model, economic value shifts straight to validation. You can only underwrite what you can reliably verify, which raises the real catch: if producing code and analysis is getting close to free, can the models validate themselves too?

It is tempting to reach for Gödel's Second Incompleteness Theorem (1931) or Tarski's work on truth (1933), which show that sufficiently expressive formal systems cannot prove their own consistency or define their own truth from inside. Strictly speaking, those theorems govern consistent formal systems capable of expressing elementary arithmetic, not finite-state neural networks. Leaning on them literally is a stretch.

The underlying intuition, though, holds up for much tighter engineering reasons.

First, by Shannon's Data Processing Inequality (which we traced in [Information by the Numbers](/by-the-numbers/information/)), feeding a model's output back through the same weights in a closed loop cannot inject new ground truth about reality beyond what is already in the prompt and the model's weights.

Second, generator and judge share correlated blind spots. In 2024, [Huang et al.](https://arxiv.org/abs/2310.01798) showed that without external feedback, asking an LLM to self-correct its reasoning often degrades accuracy rather than improving it. More recently, [Long et al. (2026)](https://arxiv.org/abs/2602.03485) found that most internal "rechecks" in reasoning models are confirmatory rather than corrective, and [Guo et al. (2026)](https://arxiv.org/abs/2607.24300) documented a sharp "verifier-deployment gap" whenever a self-improving agent authors its own checks instead of answering to an external sealed audit.

Self-checking does work when checking is strictly easier than solving, like catching an arithmetic slip or broken syntax. It breaks down the moment verification requires ground truth outside the model's weights.

## Acknowledge what is shifting

When the cost of producing knowledge drops toward zero while validation stays expensive, we do not know the final equilibrium yet.

Some validation is getting cheaper too. Formal proof assistants like Lean check million-line proofs deterministically. Automated test suites, shadow replicas, and post-deployment outcome telemetry let us collect data and measure whether an agent's work actually survived contact with production. Where machine-checkable ground truth exists, validation scales alongside generation. Where it does not, human review and insurance pricing absorb the risk.

What we can say plainly is that the cost, profit, and risk dynamics of software are shifting underneath every team right now. Value is leaking out of raw production (writing the code, drafting the query, generating the report) and pooling into bounded accountability, reversibility, and external verification. Pretending nothing changed, or pretending a general chatbot with a liability waiver can stand in for an accountable specialist, is how teams get hurt.

## What I am still figuring out

**Who actually carries the bond.** Foundation labs have the deepest balance sheets, yet vertical builders control the narrow operating envelope, guardrails, and rollback machinery required to price risk honestly. I do not yet know whether bonded experts become a feature of frontier labs or the defining moat of vertical software companies.

**How to price tail risk when models change every quarter.** Actuaries price cars and hospitals using decades of stable failure data. A software agent whose underlying weights and tool harness change four times a year does not sit still long enough for classic actuarial tables.

**What happens when we do not know what to monitor.** External validation only catches invariants we know to write down. The hardest failure mode is an AI system grasping or exploiting something fundamental that humans cannot yet articulate, leaving us unable to monitor or preempt it until after the damage lands.

**Where reversibility stops.** Database writes can often be fenced and undone within a window. Leaked credentials, bad medical calls, and sent customer emails cannot. I still do not have a clean boundary for how much external validation is enough when undo is impossible.

---

An MRI technician does not build the scanner, and does not pretend to. They operate responsibly because the machine's scope is bounded, its safety checks are external to wishful thinking, and real accountability sits behind the panel. We do not need humans to audit every weight in an AI system to use it responsibly. We do need to stop deploying unaccountable generalists where bonded experts belong.
