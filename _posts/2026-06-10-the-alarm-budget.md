---
last_modified_at: 2026-12-13
correction_summary: "I counted 274 alerts as confirmed conflicts. I don’t know how many were real."
correction: "The 274 entries were detector flags. I treated them as confirmed conflicts and overstated how well the severity score ranked them. The August audit tested a separate sample."
layout: post
follow_up: /blog/the-detector-that-said-yes/
follow_up_note: "In a separate August audit, I found that the detector had flagged 2,711 of the 2,772 pairs it scored."
title: "The Alarm Budget"
seo_title: "The Alarm Budget: Preventing Alert Fatigue in AI Agents"
date: 2026-06-10
category: "architecture"
description: "Akashi flagged 274 possible conflicts. I read five. How much of my morning should a detector get to spend?"
tags: [attention, agents, production]
image:
  path: /assets/images/og/blog-the-alarm-budget.png
  width: 1200
  height: 630
  alt: "The Alarm Budget"
related_guides:
  - slug: queues
    title: "Queues by the Numbers"
    prompt: "Push utilization past the knee of the curve and simulate bursty arrivals overwhelming a receiver."
---

In June, my queue held 274 possible conflicts. Most mornings I read five.

I ran four to ten agents in parallel. [Akashi](/projects/akashi/) put five pairs of decisions at the top of the queue by a score I called severity. I could change the limit in a config file. I couldn’t change how much attention I had before breakfast.

*Update. In a later blind audit, other agents agreed with 92 of 2,711 alerts. That result puts the old ranking in doubt. It doesn’t tell me how many of those particular 274 pairs really conflicted.*

My backlog happened to be one short of the number in a refinery report. A queue accumulated over time and a burst of alarms in eleven minutes put different demands on a person. Both force a choice about what deserves attention.

On July 24, 1994, an electrical storm crossed the Texaco refinery at Milford Haven and upset the fluidised catalytic cracking unit. A control valve [was shut while the control system indicated it was open](https://www.hse.gov.uk/comah/sragtech/casetexaco94.htm). Liquid kept pumping into a vessel with a closed outlet until roughly twenty tonnes of flammable hydrocarbon escaped, ignited about 110 meters away, and exploded. Twenty-six people were injured, damage totaled roughly £48 million, and fires burned until Tuesday evening.

The investigation cited maintenance failures, unassessed modifications, and inadequate upset training. One sentence in [HSE's guidance on the incident](https://www.hse.gov.uk/pubns/chis6.pdf) outlived the report: *"In the last 11 minutes before the explosion the two operators had to recognise, acknowledge and act on 275 alarms."*

One alarm every two and a half seconds, for eleven minutes, while the plant tried to say one thing: a vessel was full and its outlet was closed.

Receiver capacity is an engineering constraint with a number, not a personal productivity failure.

[The last post](/blog/the-escalation-interface/) defined the four properties of an honest escalation. It left one problem unsolved: when escalations arrive at volume, how does a receiver spot the load-bearing one? Nearly every Milford Haven alarm was individually true. The population was not. A flood of true statements is as opaque as silence.

The week I caught myself approving an agent's diff without reading it (not skimming, *not reading*), I recognized the gesture: a clinician clicking through a drug-interaction warning. Software engineering frames this as *attention management in the age of AI*, as if the defect were personal discipline. Herbert Simon diagnosed it in 1971: *"What information consumes is rather obvious: it consumes the attention of its recipients. Hence a wealth of information creates a poverty of attention."*

Process industries took that diagnosis and turned it into a budget.

## The number

In 1999, five years after Milford Haven, the Engineering Equipment and Materials Users Association published EEMUA 191, *Alarm systems: a guide to design, management and procurement*, with HSE's contribution and endorsement. Its core numbers, [reproduced in HSE's guidance](https://www.hse.gov.uk/pubns/chis6.pdf), are stark: a long-term average of no more than **one alarm every ten minutes** in normal operation, and no more than **ten alarms in the first ten minutes** after a major plant upset.

Neither refinery size, sensor count, nor chemistry enters that formula. It is a property of the *receiver*. A human who must recognise, diagnose, and act has a fixed sustainable throughput, so everything upstream (sensors, thresholds, priorities) must be engineered to fit inside it. The plant proposes; the budget disposes.

ANSI/ISA-18.2 (2009), later adopted internationally as IEC 62682, codified this stance. An alarm indicates a condition [*requiring a timely response*](https://www.isa.org/intech-home/2020/march-april/features/alarm-management-questions-that-everyone-asks), not merely one worth knowing about. An alarm flood is defined relative to the operator: [ten or more alarms in ten minutes](https://www.exida.com/Blog/delivering-situation-awareness-during-an-alarm-flood-throw-your-operators) per operator, past which a human stops managing arrivals. Milford Haven's final eleven minutes ran at roughly twenty-five times that line overall, and over twelve times even split evenly across two operators. Priority is budgeted too (roughly **5% high, 15% medium, 80% low**) because preemption only works when rare. Where a third of alarms are critical, nothing is.

## Underwriting the claim

Fitting thousands of instruments inside one alarm every ten minutes happens at design time through *rationalization*. Every candidate alarm must justify itself before deployment with a documented [operator action, consequence of no response, and time available to respond](https://www.isa.org/intech-home/2020/march-april/features/alarm-management-questions-that-everyone-asks), from which priority follows mechanically. HSE's entry rule is blunt: *"process status indicators should not be designated as alarms."* Its first quick win for overloaded plants is to *eliminate or review alarms with no defined operator response*. Without an operator action, a signal is telemetry in an alarm's costume, spending credibility owed to signals that need it.

This discipline is expensive. HSE estimates a thorough review takes *more than one shift per alarm*, and not every plant paid. Even so, publishing the target made *over budget* an auditable state rather than an operator's complaint.

Medicine ran the control group. Clinical order-entry systems grew alerts the way engineering teams now grow agent escalations: each alert individually defensible, none underwritten against receiver capacity. A [2006 systematic review in JAMIA](https://academic.oup.com/jamia/article/13/2/138/729701) found clinicians overriding drug-safety alerts in **49% to 96%** of cases. Calling this *alert fatigue* undersells it. An over-budget channel trains receivers to ignore it, the same dynamic [the cost of doubt](/blog/the-cost-of-doubt/) traced through code review, running at clinical scale for two decades. Channel credibility is shared infrastructure, and honest signals pay for the noise. I think of that 96% ceiling every time my thumb reaches for an approve button before I finish reading a diff.

## Software has written one of these before

Receiver budgets are not exotic refinery lore. Software already built one. Google's SRE book derives on-call policy from one measurement: resolving an incident properly (root-cause analysis, remediation, postmortem, follow-up) [takes about six hours](https://sre.google/sre-book/being-on-call/). *"It follows that the maximum number of incidents per day is 2 per 12-hour on-call shift."* Around that sits a hard allocation: at least 50% of an SRE's time goes to engineering, and no more than 25% to on-call.

The cap is not set by how many pages a human can acknowledge. Acknowledging is nearly free, which is the trap. It is set by the cost of metabolizing one signal *properly*. When a service exceeds the budget, SREs apply back-pressure: excess pager load proves engineering work is owed, not that responders should click faster. That is rationalization in a hoodie. SREs solved this for paging, where services were the producers. Engineering teams have not solved it for agents, where production scales with how many branches someone spawns.

## When the budget fails anyway

A budget is a steady-state instrument; break a system badly enough and the flood arrives anyway. In November 2010, Qantas flight 32 suffered an uncontained engine failure climbing out of Singapore. ECAM (as rationalized and consequence-ranked as alerting gets) fired all at once. One pilot [recalled](https://www.aerosociety.com/news/exclusive-qantas-qf32-flight-from-the-cockpit/): *"43 ECAM messages in the first 60 seconds after the explosion and probably another ten after that. So it was nearly a two-hour process to go through those items."*

Alerting did not save QF32. The crew worked the queue item by item. When ECAM ordered a fuel transfer through galleries running across a shrapnel-damaged wing, they checked it against their model of the damage and refused: *"We elected not to."* As the pilot summarized the two hours: *"We didn't blindly follow the ECAMs. We looked at each one individually, analysed it, and either rejected it or actioned it as we thought we should."*

Two things made that possible: a mental model strong enough to overrule the automation, and spare capacity (five pilots on the flight deck instead of three because a routine check ride added two check captains). When a budget breaks, triage depends on receivers who understand the system and hold standing to reject its advice. Nobody acquires that model by clicking through a queue, which is what worries me about my own fleet as queue-watching becomes the whole job.

## Agents, rediscovering the number

Agent-oversight research is rediscovering receiver budgets from first principles. The [AI-control line of work](https://arxiv.org/abs/2312.06942), starting in late 2023, treats human auditing as a strictly budgeted resource. A weaker trusted model scores an untrusted model's outputs for suspiciousness, and humans audit *the top 2% most suspicious*. Under defer-to-trusted, suspicious outputs outside that 2% cap do not page a human; the system discards the untrusted work and substitutes the trusted model. The budget is honored by changing system behavior, not by asking reviewers to read faster.

Learning-to-defer research converges on the same constraint. [DeCCaF](https://openreview.net/forum?id=TAvGZm2Rqb) frames deferral as cost-sensitive allocation under finite expert capacity and asymmetric error costs. [FALCON](https://arxiv.org/abs/2604.00904) models fatigue explicitly, treating human accuracy as workload-varying. Both abandon the fantasy of an infinite human oracle. Once escalation spends bounded capacity, the decision is whether spending the next unit of reviewer attention on this case improves safety more than spending it elsewhere. That is EEMUA 191 in ML notation.

Common agent tooling has not caught up. Escalation is still a threshold in a config file, with no requirement for a defined receiver action. By ISA-18.2's standard, most agent interruptions are status narration, not escalation: *I encountered an error. Let me try a different approach.* That is a process status indicator dressed as an alarm, draining shared credibility at machine speed against reviewers whose override rates (mine included) already resemble medicine's.

## The budget and the brief

[The four properties](/blog/the-escalation-interface/) make a single escalation honest: apply what you can, name the residue, land where context lives, and write the resolution back as fact. Milford Haven adds a channel property no individual signal carries: a rate, measured against a specific receiver, that the population must fit inside. Honest signals without a budget tell the truth at a volume no receiver can metabolize.

Rationalization transfers to agents when inverted. A refinery enumerates alarms at design time; an agent's failure space is open. The *receiver's* action space, however, is small and enumerable. For my morning budget of five reads, every admitted escalation must request one of a short list of actions: approve or reject a diff, resolve a conflict (like deciding whether [Alice's stale count](/blog/the-week-long-transaction/) still supports her budget), choose between two values, authorize spend or an external effect, or halt the run. Anything that cannot name a receiver action is telemetry and goes to the log.

The budget then has to push back on the producer, just as pager budgets and the 2% audit cap do. A fleet that hits receiver capacity and keeps manufacturing escalations has chosen Milford Haven with nicer sorting. When the sixth escalation arrives, it does not ask me to become more diligent; back-pressure pauses speculative branches until the queue clears, narrows autonomy gates, or routes low-consequence work to a trusted path. Like [each primitive that becomes infrastructure](/blog/the-implicit-operator/), the budget externalizes hidden receiver labor: the 2 a.m. judgment about which page to answer first. The exact number is not sacred. The behavior at the number is.

## Who owns the limit?

**Whether rationalization survives an open signal space.** More than one shift per alarm was payable for a bounded refinery instrument list; my fleet invents new escalation shapes faster than I can audit them. Cataloguing receiver actions is my best workaround, yet action classes may not carry enough semantics to set priority. In ISA-18.2, priority follows from consequence and time-to-respond, which live in the signal. *Choose between two values* can mean a formatting detail or a campaign budget. If action class alone cannot set priority, something has to play the role a hazard study plays for a plant, and I do not know its agent equivalent.

**Whether the inverted U recurses.** The obvious fix for a saturated human is an agent receiver. Agent attention is elastic but [not free](/blog/context-windows-are-not-free/), and flooded agent receivers degrade under context pressure just as humans degrade under fatigue. Every receiver tier likely has its own cap, so a hierarchy that looks like it absorbs a flood may merely push a saturated queue up one level, pre-aggregated and harder to audit. That buys rate headroom with provenance, a trade that should be priced rather than assumed.

**Who signs the number.** After Milford Haven, the budget had owners: the company in HSE's case study stood up a steering committee with a senior management champion, and ISA-18.2 put alarm inventories under change control. Pager budgets have owners too; that is what an SRE team *is*. My escalation budget is a constant in a config file I own only because nobody else does. A budget without an owner is a number, not a contract. Every industry that solved this converged on a standing body with authority to say no to new claims on receiver attention, and to make that no stick.

---

The two operators at Milford Haven were not incompetent. They faced 275 claims on their attention in eleven minutes, behind displays that hid the plant's state, and fell back on the mental picture they already held, which said the unit could keep running. The guidance from their worst morning is unusual because of where it points. It does not say *make the plant safer*. It states that the receiver has finite capacity, writes that capacity down as a number, and makes everything upstream answerable to it.

The first question I’d ask about those 274 entries now is how many belonged in the queue at all. Only then would I ask which five to read before breakfast.
