---
last_modified_at: 2026-12-13
correction: "A PostgreSQL serialization error does not reliably name the other transactions involved. I also missed existing agent checkpoint and resume support."
layout: post
title: "The Escalation Interface"
seo_title: "The Escalation Interface: Honest Alerts for AI Agents"
date: 2026-06-01
category: "architecture"
description: "FirstEnergy's alarm processor froze in 2003, turning silence into a lie before fifty million lost power. An honest escalation interface never fails quiet."
tags: [attention, agents, production]
image:
  path: /assets/images/og/blog-the-escalation-interface.png
  width: 1200
  height: 630
  alt: "The Escalation Interface"
related_guides:
  - slug: the-grid
    title: "The Grid by the Numbers"
    prompt: "Trip a power plant, watch grid frequency drop, and trace how a local fault turns into a cascade."
---

At 14:14 EDT on August 14, 2003, a race condition hung the XA21 alarm and event processor in FirstEnergy's Akron control center without propagating the failure to the operator console. Over the next two hours, transmission lines sagged into trees and tripped, neighboring utilities called Akron to ask what was going on, and FirstEnergy's operators looked at calm screens and said nothing was wrong. By 16:13, fifty million people across eight U.S. states and Ontario were without power (documented in the [U.S.–Canada Power System Outage Task Force report](https://www.energy.gov/sites/default/files/oeprod/DocumentsandMedia/BlackoutFinal-Web.pdf)).

The layer meant to tell operators *the system is no longer in the state you think it is* had failed silently, and its silence looked identical to normal operation.

## What an escalation interface is for

An escalation interface is the layer of a system that tells a competent receiver what the system could not honestly decide for itself. Every system that automates something has one, implicitly or explicitly. `patch`, in 1985, [had one](/blog/the-false-conflict/): a hunk it could not place was written to a `.rej` file in the working directory. Terraform has a `plan` step that emits a structured artifact for a human eyeball before any byte moves. Postgres, when it cannot serialize a transaction, raises a [structured error](https://www.postgresql.org/docs/current/transaction-iso.html#XACT-SERIALIZABLE) that tells the caller the transaction failed. PagerDuty is one. Three-Mile Island's control room was one. The XA21 alarm subsystem was one. Each is a contract about how a system tells the truth at the moment it has run out of the ability to do its own job.

Across the posts in this series, the recurring claim has been that [each primitive that becomes infrastructure](/blog/the-implicit-operator/) is something the operator used to do. Idempotency was a header that absorbed what the retry-attentive operator used to handle. The plan/apply split externalized the operator's pre-commit eyeball. Structured errors externalized the operator's parser. Each of those is, in its own way, an escalation interface: a structured signal from the system to the operator about a state the system cannot honestly resolve alone. The interface gets richer over decades as more of the operator's judgment gets pulled into the wire.

The XA21 failure is what happens to a system whose escalation interface has, itself, become an implicit operator. Nobody was watching whether the alarm processor was alive. The alarm processor was supposed to be the thing that told you whether anything was wrong, and the question *is the thing that tells me whether anything is wrong itself wrong* was outside its scope.

## The anatomy of an honest signal

Read closely, the artifacts in the list above share a shape. `patch`'s `.rej` file is the cleanest specimen, because Larry Wall designed the workflow around four properties that have to hold at once or the contract breaks.

The first is that the system applies what it can before it escalates. `patch` puts every hunk it can honestly place into the file. The receiver is not asked to redo the work the tool could do; the receiver is asked to decide the part the tool could not. The XA21 system did not do this. When the alarm processor hung, it did not partially deliver; it stopped entirely. The operators did not see *here is what is fine and here is what I am not sure about*. They saw *everything is fine*, which was a lie composed entirely of silences.

The second is that the residue is named precisely. A `.rej` file contains the exact hunk that could not be placed, with its original context. The receiver does not have to reconstruct what the tool was trying to do. Postgres gives a useful counterexample. [SQLSTATE 40001](https://www.postgresql.org/docs/current/mvcc-serialization-failure-handling.html) tells the caller to retry the entire transaction. It needn’t identify the other transactions involved. Terraform's plan names every resource it will create, modify, or destroy, with the existing and proposed values side by side. The XA21 failure names nothing: the operators received no signal at all, and the signals they did receive, phone calls from neighboring utilities, did not name what was wrong in terms their consoles could confirm.

The third is that the signal lands where context lives. A `.rej` file appears in the working directory, next to the source the receiver is already editing. A Postgres error returns on the connection that issued the conflicting statement. A page goes to the on-call engineer whose service is implicated. When XA21 was working, alarms landed on the operator console of the team responsible for the relevant region. When the processor hung, the *meta-signal* (*the thing you rely on is not working*) landed nowhere. IT staff at FirstEnergy eventually noticed the processor was down, but the chain that would have told the control-room operators in time did not exist.

The fourth is that the receiver's resolution lands back as a normal write. When a human resolves a `.rej` file, they edit the source. The edit is indistinguishable from any other edit; it shows up in `git diff` and gets committed normally. The resolution is a fact in the audit trail, not a side-channel acknowledgment. The XA21 case never reached this property because it never reached the first three; the conversation between AEP and FirstEnergy was a phone call, and there is no record on the FirstEnergy control system of the moment the operators were told something was wrong and disbelieved it.

The four properties are not a checklist. They are the anatomy of an honest signal at the moment a system runs out of the ability to do its own job. A system that has them tells the truth. A system that has lost any of them tells a partial truth, which is usually indistinguishable from a lie.

The four properties assume a precondition they do not name: that the signal fires at all. XA21 failed there first, before any of the four could apply, which is why the blackout is the limiting case of an escalation interface and not a clean specimen of one. The four describe how an escalation tells the truth once it happens; XA21 is what happens when the layer that would tell the truth is the one thing nobody is watching.

## What modern systems lose

The four properties also pull against one another. Postgres delivers a serialization failure to the right connection. Keeping part of the transaction would break atomicity. What the caller needs here is a reliable signal to retry the whole decision, including the reads that led to the writes.

An agent can lose all four properties by reducing a failed call to *Something went wrong. I’ll try again.* But the framework can help. [LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) let a workflow checkpoint its state, pause for a human decision and use the response when it resumes. The application still has to tell the reviewer what happened. After a timeout, did the payment go through? What would a retry do?

The reason this matters is not that the failures are dramatic. They mostly aren't. The reason it matters is the rate. [The cost of doubt](/blog/the-cost-of-doubt/) argued that verification is paid from a finite human attention budget. An escalation interface that costs more per receipt than the system saves by automating the rest is the same mechanism in a different dress. At agent throughput, the rate of escalations *is* the system's throughput. A four-lies-per-failure interface bankrupts the receiver's attention well before the system's compute budget gets close to the question.

## What the brief looks like, for Alice

The trilogy of database posts that preceded this one ([branching](/blog/branching-came-late-to-data/), [promote](/blog/the-false-conflict/), [the week-long transaction](/blog/the-week-long-transaction/)) ended with a question about stale reads. Alice forks production, runs a hundred queries over four weeks, makes decisions, comes back to promote. Among those decisions is a campaign budget set against `SELECT count(*) FROM orders WHERE total > 100`, which returned forty-seven on day three. Production has since accepted matching orders Alice never saw. The count is now stale by an amount the system can compute.

Here’s the brief I’d want Alice to get. *On day three you counted forty-seven orders over $100. Four more now match. Your campaign budget used that count. Here are the four rows and the proposed budget. Keep the budget or recalculate?*

That assumes the system recorded the dependency between query and budget. Keep the proposed work intact while Alice decides, record her answer and validate again before committing the dependent writes together.

A message that says *merge failed* leaves Alice to reconstruct the last four weeks. The brief gives her one decision to make.

## When the receiver is another agent

Those four properties assume a human receiver who already brings context to the screen. If the receiver is a downstream agent, *lands where context lives* breaks down: a second agent will not have read the day-three campaign budget Alice wrote, and sees only what the system surfaces. An agent-to-agent escalation probably needs enough provenance attached to acquire context cheaply.

They also leave open what happens when escalations arrive at volume. XA21 failed because nothing arrived; an active fleet of agents fails the other way, by burying a real decision in a flood of individually valid prompts. That is the budget problem I'll look at next.
