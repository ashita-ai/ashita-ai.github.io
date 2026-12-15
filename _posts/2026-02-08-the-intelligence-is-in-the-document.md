---
layout: post
last_modified_at: 2026-12-13
correction: "I overstated what the example established. Better instructions helped on this repository. I did not compare models."
title: "What the Model Needed to Know About My Repository"
seo_title: "What to Put in CLAUDE.md After a CI Failure"
date: 2026-02-08
category: "building-with-agents"
description: "Three CI failures in one afternoon taught me what to put in CLAUDE.md, what to leave in the Makefile and what to enforce in CI."
tags: [agents, comprehension, architecture]
image:
  path: /assets/images/og/blog-the-intelligence-is-in-the-document.png
  width: 1200
  height: 630
  alt: "What the Model Needed to Know About My Repository"
---

In one afternoon building Akashi (Go, Postgres, Atlas migrations), my coding agent pushed code that failed CI three times in a row for the same underlying reason.

**First failure:** dependency drift. The agent imported `godotenv` directly while `go.mod` still listed it as indirect. CI runs `go mod tidy && git diff --exit-code go.mod go.sum`.

**Second failure:** migration checksum mismatch. A previous session added a migration file without running `atlas migrate hash`. CI runs `atlas migrate validate`.

**Third failure:** linter catch. `golangci-lint` found an ineffectual variable assignment, incrementing a counter after its last use. The linter was not installed locally, let alone listed in the pre-commit checklist.

Every one of these checks existed in CI and in the Makefile. The agent had read the Makefile and still did not run them.

## Information versus instruction

Knowing a command exists in a Makefile is different from having it as an explicit pre-commit directive. By the time CI catches a missing `go mod tidy`, you have already pushed, waited for the runner, read the logs, fixed it, and pushed again.

Each of those failures became a concrete line in `CLAUDE.md`, or a local hook that runs automatically before a commit lands. An experienced engineer internalizes "always run the linter" after one CI failure and rarely needs it written down again. An agent starts every session fresh, so `CLAUDE.md` is an onboarding doc for an engineer who gets re-onboarded every time you open a terminal.

Writing down the command gives the agent a chance to run the check earlier. Only the build (or a pre-commit hook) can actually enforce that it passed.

## What belongs in the file

I could have switched models after the third failure, or I could try the cheaper experiment first: give the same agent the exact commands the build expects and watch the next session. A model upgrade might help too, though I didn't run that comparison.

[I wrote previously](/blog/what-i-learned-building-four-tools-with-ai-agents/) about `CLAUDE.md` evolving across four open-source projects. Early versions were skeletal; later versions added concrete pre-commit commands and repo-specific gotchas after each failure.

A useful `CLAUDE.md` is operational rather than aspirational: `go test -race ./...` and `golangci-lint run ./...`, not "write clean, tested code." [Anthropic's own guidance](https://code.claude.com/docs/en/best-practices) recommends including only what the agent cannot infer from code alone, and keeping it short enough that it actually gets followed. A 40-page instructions file gets ignored the same way a 40-page onboarding doc gets ignored.

## Who maintains the instructions?

In Akashi, the agent updated `CLAUDE.md` when I told it to after a failure, never on its own. Right now human frustration is still the curation filter. An agent that automatically appends every lesson it encounters will bloat the file into noise within two weeks, and once ten engineers share a repository with different conventions, the instructions file becomes a governance problem that needs an owner.

My real test is a fresh session: does the agent run the right check without me bringing it up? And if it skips the check anyway, CI and local hooks still have to catch it.
