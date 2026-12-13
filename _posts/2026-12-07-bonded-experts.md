---
layout: post
title: "Bonded Experts"
seo_title: "Bonded Experts: Surety Bonds and Liability for AI Systems"
date: 2026-12-07
category: "architecture"
description: "When nobody understands the bottom of an AI stack, surety bonds let insurers price loss distributions and shift value to external verification."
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

How well does an MRI technician understand the superconducting magnets or embedded radio-frequency firmware inside a multi-million-dollar scanner? Not deeply, and they do not need to. They know the operating envelope, the safety checklist, and when to hit stop, while the manufacturer, hospital, and regulators carry the engineering and legal liability underneath.

There is a real catch in that analogy. An MRI technician is not building the scanner; somewhere down the chain, an engineer at the manufacturer understands the magnet. With AI-generated software or frontier model weights, there may be nobody at the bottom of the stack.

That is precisely where a **bond** comes in. In finance and construction, a surety bond is a straightforward contract: a third party puts real capital on the line and pays out if the bonded party fails to perform. Crucially, an underwriter does not need to understand the internal mechanism of a complex system. They only need to price its loss distribution.

## Reversibility, both technical and financial

Society never solved high-stakes operations through total human comprehension or zero failure. Doctors, lawyers, pilots, and database administrators all work inside systems too deep for one person to audit, and they still cause real damage. We made trusting them responsible by pairing bounded expertise with two forms of reversibility.

Technical reversibility lets you undo a mistake before the damage becomes permanent: roll back the database write, drain the canary, hit stop on the scanner. Financial reversibility handles everything that cannot be undone. You cannot unsend a bad customer email, un-sign a flawed audit, or undo a medical error, so malpractice insurance and surety bonds exist to pay for the damage and force the party holding the exposure to be extra careful on the parts the rest of us cannot inspect.

Medicine learned that lesson the hard way, moving from self-experimentation to disciplined trials. In 1884, surgeon [William Stewart Halsted](https://pmc.ncbi.nlm.nih.gov/articles/PMC11610913/) pioneered nerve-block anesthesia by injecting cocaine into himself and his colleagues, leaving himself addicted for life because medicine had no blinded trials or dosage envelopes yet. Sixty-five years later, psychiatrists began using [lithium](https://pmc.ncbi.nlm.nih.gov/articles/PMC12030015/) for bipolar disorder, turning a toxic salt whose exact molecular mechanism is still not fully understood into a standard treatment through controlled trials, tight dose bounds, and serum blood-level monitoring. Experimental discipline and liability close the gap when theory cannot.

Current AI deployment breaks that contract. Look at [Anthropic's Commercial Terms](https://www.anthropic.com/legal/commercial-terms) ("the services and outputs are provided 'AS IS' and 'AS AVAILABLE' without warranty of any kind") or [OpenAI's Terms of Use](https://openai.com/policies/terms-of-use/). Every major foundation model handles effectively infinite input cardinality and carries zero financial liability when it invents a statute, drops a table, or misses a security edge case.

You cannot actuarially price a twenty-dollar-a-month API that answers questions about tax law, Postgres locking, and pediatric dosing in the same text box. Meaningful adoption in high-stakes work requires **bonded expert systems**: narrower, domain-bounded models and agent harnesses whose operating envelope is tight enough to underwrite.

Waymo is already the proof of concept. It does not sell an "as-is" driving API; it owns the full operating envelope and carries commercial auto liability whenever its driver is engaged. Across 25.3 million fully autonomous miles, [Swiss Re claims data](https://waymo.com/blog/2024/12/new-swiss-re-study-waymo/) recorded an 88% reduction in property-damage claims and a 92% reduction in bodily-injury claims against human drivers. In software, insurers are beginning to underwrite bounded deployments after technical due diligence: Lloyd's-backed [Armilla AI](https://www.armilla.ai/resources/armilla-ai-expands-lloyds-backed-ai-liability-limits-to-25m) expanded standalone AI liability coverage to $25 million in January 2026 for generative models and autonomous agents, alongside [Munich Re's performance guarantees](https://www.munichre.com/en/solutions/for-industry-clients/insure-ai.html).

Waymo's 25.3 million miles is a calibration record across millions of decisions, which is exactly what poker player Annie Duke (*Thinking in Bets*, 2018) warns you not to replace with a single outcome, a trap she calls "resulting." A sound decision can still hit bad luck, and a reckless hallucination can get lucky. Bonded experts cannot be graded by one lucky run or one freak failure; they have to be underwritten on loss distributions across scale, backed by hard process invariants.

## Why models cannot grade their own homework

Once a provider has to bond an expert model, economic value shifts straight to validation. You can only underwrite what you can reliably verify, which raises the practical catch: if producing code and analysis is approaching zero cost, can the models validate themselves too?

Not reliably, for two concrete engineering reasons.

First, by Shannon's Data Processing Inequality (which I traced in [Information by the Numbers](/by-the-numbers/information/)), feeding a model's output back through the same weights in a closed loop cannot inject new ground truth about reality beyond what is already in the prompt and the weights.

Second, generator and judge share correlated blind spots. In a 2024 ICLR paper, [Huang et al.](https://arxiv.org/abs/2310.01798) showed that without external feedback, asking an LLM to self-correct its reasoning often degrades accuracy rather than improving it. More recently, [Long et al. (2026)](https://arxiv.org/abs/2602.03485) found that most internal "rechecks" in reasoning models are confirmatory rather than corrective, and [Guo et al. (2026)](https://arxiv.org/abs/2607.24300) documented a sharp "verifier-deployment gap" whenever a self-improving agent authors its own checks instead of answering to an external sealed audit.

Self-checking works when checking is strictly easier than solving, like catching an arithmetic slip or broken syntax. It breaks down the moment verification requires ground truth outside the model's weights.

I learned this the hard way building live branch-promotion and merge infrastructure for managed PostgreSQL. Generating an agent's data backfill on a branch is the easy part. Making it safe to land onto a live production primary takes almost none of the generation budget and nearly all of the engineering: rehearsing on a shadow replica, fingerprinting twelve system catalogs, locking keys in canonical order, and capturing synchronous undo pre-images so landed writes stay technically reversible. None of that validation can live inside the prompt. It has to live in Postgres itself.

## Acknowledge what is shifting

When the cost of producing knowledge drops toward zero while validation stays expensive, we do not know the final equilibrium yet.

Some validation is getting cheaper too. Formal proof assistants like Lean verify proofs mechanically, from standard libraries over a million lines long to [machine-generated proofs nobody has read through](/blog/the-supervisor-was-supposed-to-be-smarter/). Automated test suites, shadow replicas, and post-deployment outcome telemetry let us measure whether an agent's work actually survived contact with production. Where machine-checkable ground truth exists, validation scales alongside generation. Where it does not, human review and bonded underwriting absorb the risk.

What is already clear is that the cost, profit, and risk dynamics of software are moving underneath every team. Value is leaking out of raw generation and pooling into external verification and bounded, insurable accountability.

## What I am still figuring out

**Correlated failure across an entire underwriting book.** Version churn (models changing weights four times a year) is the smaller actuarial headache. The bigger problem is correlated risk: every customer running the same model version shares the same latent failure modes, which breaks the independence assumption insurance pricing relies on. A narrow harness bounds any single policy's blast radius, yet correlation across the whole book remains.

**Who actually carries the bond.** Foundation labs have the deepest balance sheets, yet vertical builders control the narrow operating envelope, guardrails, and rollback machinery required to price risk. I do not yet know whether bonded experts become a feature of frontier labs or the defining moat of vertical software companies.

**What happens when we do not know what to monitor.** External validation only catches invariants we know to write down. The hardest failure mode is an AI system exploiting or missing something fundamental that humans cannot yet articulate, leaving us unable to monitor or preempt it until after the damage lands.

---

An MRI technician does not build the scanner, and does not pretend to. Even when nobody sits at the bottom of an AI stack, responsible operation is still possible: bound the scope, keep every check external to the model, reverse what can be undone technically, and bond what cannot.
