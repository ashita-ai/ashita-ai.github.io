---
layout: post
last_modified_at: 2026-12-13
correction: "I left the time of the refund ambiguous. A preflight write check alone cannot guarantee the reviewed set will still match. I also narrowed the claim about transactional DDL."
title: "Promote the Work, Not the Bytes"
seo_title: "Promote the Work, Not the Bytes: Database Branch Promotion"
date: 2026-08-23
category: "architecture"
description: "A refund arrives between rehearsal and commit. Whether the database should proceed depends on what you approved. Was it a rule or a list?"
image:
  path: /assets/images/promote-the-work-not-the-bytes.jpg
  width: 1200
  height: 630
  alt: "Bare tree branches forking against a pale sky"
tags: [branching, data, reversibility]
related_guides:
  - slug: postgres
    title: "Postgres by the Numbers"
    prompt: "Estimate copy-on-write branch storage, WAL replay, and MVCC behavior under long-running work."
---

*I’m CTO at [Ardent](https://tryardent.com). This essay explores a design question. For current product capabilities, see Ardent’s documentation.*

In May I [wrote about Alice](/blog/the-week-long-transaction/), who forked production, worked on the branch for four weeks, and wanted her work folded back in. I could not answer which of her answers were still true.

I was asking for more than I needed. Some answers are cheap to recheck. Certifying every assumption behind four weeks of work is a much harder promise. For a repeatable change I’d rather ask a smaller question. What happens if I run it against today’s data?

For this design I’m assuming the proposal can be rerun. A hand-edited row with no record of how the analyst chose it falls outside that assumption.

There is already a name for that instinct, and it is rebase.

A Git merge can bring two histories together. A rebase replays commits onto a new base. The part I want to borrow is the idea of carrying a description of a change forward.

Which description should I carry across a database branch?

The unit of promotion is a proposal: the SQL or migration or program, the tests that say it worked, and a list of what it touches outside the database. Then four steps.

**Rehearse.** Cut a fresh copy of production at today's head and run the work there, locking nothing on the primary. Record what it touched: writes by row, reads by table, because a `WHERE` clause cannot be reduced to a list of keys without losing the rows that do not exist yet.

**Seal.** Check whether a row the rehearsal wrote has changed since the snapshot. If so, refuse this attempt and rehearse again. A clean check buys a narrow fact about those rows at that instant. Another transaction could insert a qualifying order or change a rule in a table we only read. Neither change invalidates the write-set check. Both can invalidate an approval.

**Land.** Declare what the reviewer authorized. If the proposal covers whoever qualifies now, rerun the query on the primary and check the postconditions in the same transaction. If the reviewer approved a specific list, compare the actual identities and versions with that list and abort on drift. Choose isolation and locking for the invariant. At [Read Committed](https://www.postgresql.org/docs/current/transaction-iso.html), two statements can see different snapshots. On a serialization failure, retry the whole transaction and repeat the checks.

**Commit or refuse.** Write the verdict and any pending external effects in the same transaction as the database changes. A worker delivers committed effects with an idempotency key. A crash after delivery but before acknowledgement can cause a retry. The receiver has to tolerate it.

The analogy breaks in two places.

**A refund arrives.** The rehearsal found 1,204 orders with payments that failed over thirty days ago. Support updates one of those rows to mark a refund. If the refund commits before the seal, refuse and rehearse again. If it commits after the seal but before the landing statement takes its snapshot, the replay sees 1,203 eligible orders. A rule-based approval can proceed. A list-based approval must stop. This example assumes no other concurrent changes.

**An order arrives.** A backfill adds an old failed payment. Every rehearsed row is untouched. The same predicate now finds 1,205. If a refund also removed an order, the count could even stay at 1,204 while the customer list changed.

The interesting decision is whether the reviewer signed a rule or a list. A check on the original write set can’t answer that for them.

## Where replay runs out

**The derivation gap.** An agent that spent a week making judgment calls produced state instead of steps, and there is nothing to re-run. Capturing the session as a replayable object might answer that, or might only move the problem.

**Schema changes.** Some fit in a transaction. [Postgres permits an ordinary index build inside a transaction block](https://www.postgresql.org/docs/current/sql-createindex.html) but forbids a concurrent one there. A phased migration needs a different way to establish when the last consumer has stopped using the old schema.

**How coarse the seal can be.** Rejecting every write anywhere on a table we read can starve a busy system. Checking only the rows we wrote is cheaper. I want to measure the retry rate for each policy against the mistakes it leaves for the final transaction to catch.

---

Take the last ten changes an agent made to your database. How many could you hand to a machine as a re-runnable proposal with a test attached? If the answer is most, this model covers real work. If it is two, it covers a corner.

Is *refused* an answer your team can live with? And where does re-execution break in your schema? Not in principle. Yours.

If you have landed a long-lived branch on a live primary, I want to hear what it cost: [cal.com/evanvolgas](https://cal.com/evanvolgas).
