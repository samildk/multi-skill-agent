# Multi-skill agent

A CLI agent built with LangGraph. It reads a Persian or English prompt, picks up to two of four skills (Summarizer, Translator, Calculator, General Chat) and answers.

## Run

Needs Python 3.11+ (developed on 3.14) and a free [OpenRouter](https://openrouter.ai/keys) key.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # add your OPENROUTER_API_KEY
PYTHONPATH=src python -m agent.cli
PYTHONPATH=src python -m agent.cli "What is 15% of 240000?"
```

| Variable | Meaning |
|---|---|
| `OPENROUTER_API_KEY` | Your OpenRouter key |
| `MODEL_NAME` | Model ID, preset in `.env.example` |

Tests (no API calls): `pytest -q`. Evaluation: `PYTHONPATH=src python scripts/evaluate.py`.

## Model

`google/gemma-4-26b-a4b-it:free` through OpenRouter. It is free-tier and has 26B total parameters (mixture of experts, about 4B active), under the 35B limit.

## Architecture

```mermaid
graph TD
    START --> router
    router -->|unclear| clarify --> END
    router --> skill1[first skill]
    skill1 -->|second skill| skill2[second skill]
    skill1 --> combine
    skill2 --> combine --> END
```

- **router** returns a Pydantic `RouteDecision` (`skills`, `chained`, `needs_clarification`) through tool calling. Pydantic rejects unknown, repeated or more than two skills.
- **One node per skill**, so each has its own prompt and can be tested alone.
- **combine** builds the final answer.

## Two skills

Skills run one after the other, in the router's order.

- **Chained** ("summarize and translate"): the second skill receives the first result, and only the final result is shown.
- **Independent** ("calculate this and translate that"): each skill receives only the original prompt, and both results are shown.

Independent skills could run in parallel. I chose sequential execution to keep one simple path and to avoid free-tier rate limits.

## Fallback

- Text with no instruction, or an unclear request: the agent asks what you want, because guessing could produce a confident wrong answer.
- A clear request that fits no other skill: General Chat.
- Invalid router output: one retry, then General Chat.
- API errors: up to 5 retries, then a message asking you to try again.

## Calculator

The model only writes the expression and calls the `calculate` tool. The tool walks the Python syntax tree with a whitelist of operations (no `eval`), limits input and result size, and accepts Persian digits. The result is printed directly, so the model cannot change it.

## Prompt engineering

I started with a short prompt, ran real examples, and changed it only for failures I saw. History is in `docs/prompt_log.md` and the git log.

| Skill | Approach | Status |
|---|---|---|
| Router | Skill definitions, rules, examples in both languages | v2 |
| Summarizer | Source language, no new facts, text treated as data | v2 |
| Translator | One translation only, default direction Persian ↔ English | v1 |
| Calculator | Must call the tool, percentages written as division | v1 |
| General Chat | Concise, replies in the user's language | v1 |

**Example: Summarizer.** v1 said "Write the summary in the same language as the original text. Do not translate it." For a Persian text with "summarize and translate to English", it still answered in English. v2 puts the output language first, explains that a later step translates, and shows a Persian example.

**Example: Router.** v1 only listed the skills and sent a bare Persian statement to the translator. v2 added when to ask for clarification.

## Persian

Persian and English use the same graph. Prompts include Persian examples, the calculator converts Persian and Arabic digits and symbols, and fixed messages (clarification, calculation error) are chosen by script detection. Some terminals display right-to-left text badly; the text itself is correct.

## Evaluation

15 prompts not used while tuning: clear, two-skill, ambiguous and tricky, in both languages. Result: **15/15** skill detection, **15/15** with correct order and chaining. Details in `eval/report.md`.

This is a small set, written alongside the prompts and run once, so real accuracy will be lower. It measures routing only, not answer quality.

## Known limitations

- No memory: after a clarification question you must repeat the whole request.
- Free models are rate-limited and may disappear.
- The calculator has no modulo, equations or units, and `%` always means percent.
- Persian detection checks for Arabic-script letters only.
- Injection resistance relies on prompts and is not tested thoroughly.

For production: a larger evaluation set including answer quality, logging and tracing, a fallback model, caching and CI.

## Assumptions

- "Summarize and translate" means only the translated summary is wanted.
- With no target language, Persian is translated to English and other languages to Persian.
- A CLI with one independent request at a time is enough.

## AI usage

I used Claude Code (Claude Opus and Sonnet) throughout. I gave it the task brief and asked for step-by-step guidance. It proposed the architecture and wrote the code, prompts, tests, evaluation cases and this README draft, plus the initial project skeleton. I ran the commands, added the files, tested the results and shared errors and outputs with it for fixes.