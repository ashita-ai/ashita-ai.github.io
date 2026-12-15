---
sitemap: false
layout: post
last_modified_at: 2026-12-13
correction: "I implied that other evaluation tools lacked cost visibility. DeepEval and Promptfoo also expose costs."
previous_date: 2025-12-12
title: "LLM Evals Should Not Be a Black Box"
date: 2026-01-10
category: "architecture"
description: "LLM evaluation suites should not deliver surprise API bills. Arbiter tracks cost per evaluator and test case natively in extensible Python."
tags: [evals, architecture, open-source]
image:
  path: /assets/images/og/blog-introducing-arbiter.png
  width: 1200
  height: 630
  alt: "LLM Evals Should Not Be a Black Box"
---

*December 2026 update. I archived [the Arbiter repository](https://github.com/ashita-ai/arbiter). This article describes the original release.*

*The original Python package was published as `arbiter-ai`.*

---

I ran an evaluation suite last month. 858 test cases, five evaluators, four models. The bill was $247.

I did not know this until the invoice arrived.

## The visibility problem

I wanted a line item for each model-backed check. How much of that $247 went to evaluating factuality, and how much went to comparing pairs of answers?

This matters because evaluation is iterative. You run a suite, tweak a prompt, run again. Without real-time cost visibility, you cannot make informed tradeoffs. Should you use GPT-4 or Haiku for this evaluator? How much does adding a factuality check cost per test case? These questions have answers, but most frameworks do not surface them.

## Cost as a first-class concept

Arbiter tracks every LLM interaction automatically. No manual instrumentation. No log parsing. The cost shows up as you run evaluations:

```python
from arbiter_ai import SemanticSimilarityEvaluator

evaluator = SemanticSimilarityEvaluator()
result = await evaluator.evaluate(
    output="Paris is the capital of France.",
    reference="The capital of France is Paris."
)

print(f"Score: {result.score}")
print(f"Cost: ${result.cost:.4f}")
```

Every `EvaluationResult` includes cost. Batch evaluations aggregate costs. You can filter and analyze by evaluator, by model, by test case. The data is there because ignoring it is not an option.

## What you can evaluate

Arbiter ships with evaluators for common needs:

| Evaluator | What it measures |
|-----------|------------------|
| Semantic Similarity | How close is the output to a reference? |
| Factuality | Are the claims supported by provided context? |
| Groundedness | Does the output stay within source material? |
| Relevance | Does the output address the query? |
| Custom Criteria | Whatever you define |
| Pairwise Comparison | Which of two outputs is better? |

The pairwise evaluator is useful for A/B testing prompts. The custom criteria evaluator handles domain-specific requirements. Need to check if a response maintains a formal tone? Define the criteria, pass it to the evaluator.

## Building your own

The framework uses a template method pattern. Extend `BasePydanticEvaluator`, implement four methods, and you have a custom evaluator with cost tracking built in:

```python
from arbiter_ai import BasePydanticEvaluator, Score
from pydantic import BaseModel, Field

class ToneResponse(BaseModel):
    score: float = Field(ge=0.0, le=1.0)
    detected_tone: str
    explanation: str

class ToneEvaluator(BasePydanticEvaluator):
    @property
    def name(self) -> str:
        return "tone"

    def _get_system_prompt(self) -> str:
        return "You evaluate whether text matches a specified tone..."

    def _get_user_prompt(self, output: str, **kwargs) -> str:
        tone = kwargs["tone"]
        return f"Evaluate if this text matches '{tone}' tone:\n{output}"

    def _get_response_type(self) -> type[ToneResponse]:
        return ToneResponse

    def _compute_score(self, response: ToneResponse) -> Score:
        return Score(
            value=response.score,
            metadata={"detected_tone": response.detected_tone}
        )
```

The base class handles LLM client management, structured outputs via PydanticAI, token counting, and cost calculation. You focus on the evaluation logic.

## No platform required

Arbiter is a library. Install it, configure API keys, run evaluations. There is no platform signup, no external server, no vendor lock-in.

Results persist to PostgreSQL or Redis if you want durability. Otherwise they live in memory. The choice is yours.

Provider support includes OpenAI, Anthropic, Google, Groq, Mistral, and Cohere. Switch models by changing a string.

## Alternatives

There are more mature options.

[DeepEval](https://github.com/confident-ai/deepeval) integrates with pytest. Its [metric interface](https://github.com/confident-ai/deepeval/blob/main/deepeval/metrics/base_metric.py) includes `evaluation_cost`.

[Promptfoo](https://www.promptfoo.dev/docs/configuration/expected-outputs/deterministic/#cost) lets you set a cost ceiling with an assertion when the provider reports costs.

[RAGAS](https://github.com/explodinggradients/ragas) is worth a look if you’re evaluating retrieval pipelines.

I wanted to extend an evaluator in Python, use PydanticAI for the model call and get the cost back in the same object as the score. That’s where Arbiter fit.

## When to use it

Arbiter makes sense if:

- You run LLM evaluations regularly
- You care about what those evaluations cost
- You want to build custom evaluators without reinventing infrastructure
- You prefer libraries over platforms.

It does not make sense if:

- You need a visual dashboard (use a platform instead)
- You run evaluations rarely enough that cost does not matter
- You want managed infrastructure

## Try it

```bash
pip install arbiter-ai
```

```python
import asyncio
from arbiter_ai import FactualityEvaluator

async def main():
    evaluator = FactualityEvaluator()

    result = await evaluator.evaluate(
        output="The Eiffel Tower is 330 meters tall.",
        context="The Eiffel Tower, located in Paris, stands at 330 meters."
    )

    print(f"Factual: {result.score:.0%}")
    print(f"Cost: ${result.cost:.4f}")

asyncio.run(main())
```

The [archived repository](https://github.com/ashita-ai/arbiter) preserves the original examples.

## Which cost belongs on the dashboard?

Whether cost-per-eval is the right metric to optimize around. Some teams run evals rarely enough that cost does not matter. Others run them so frequently that cost dominates. The framework treats both the same.

I am also uncertain about LLM-as-judge reliability for subjective evaluations. Factuality has a ground truth. Tone does not. The evaluator scores feel precise but may not be accurate for criteria without clear right answers.

---

*This is part of a series on the tools I am building at Ashita AI. See also: [Engram](/blog/introducing-engram/), memory that does not lie. [Tessera](/blog/introducing-tessera/), data contracts for agentic engineering. [Conduit](/blog/introducing-conduit/), intelligent LLM routing. For why evals alone are not enough, see [Your Evals Won't Save You](/blog/your-evals-wont-save-you/).*
