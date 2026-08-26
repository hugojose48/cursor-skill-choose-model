---
name: choose-model
description: >-
  Picks which Cursor model a task should run on for a Pro Plus account (Composer
  2.5 Fast, Grok 4.6, Auto Cost, GPT-5.6 Sol/Terra/Luna, Claude Opus 5) and which
  model slug to pass to a Task subagent, so routine work stays in the generous
  pool and the metered pool is spent only where it pays for itself. Use at the
  start of a task, before launching a subagent, when the user asks which model to
  use or how to route models, when the user worries about model spend, or when
  the kind of work changes (planning, review, implementation, debugging, deploy,
  security).
---

# Choose model

Pro Plus bills from two pools: **Cursor Models**, generous, and **Other Models**, capped for the month. So the question is never "which model is best" — it is "what is the cheapest model that will not get this wrong". Work out of the Cursor pool by default, and spend Other Models only on planning, review, GPT-5.6 Terra and Claude Opus 5.

Two standing limits:

- **Never name a model that is not in the picker**, whoever asks for it. Not a guess, not a near-miss, not a more expensive cousin standing in for it. The picker and the `Task` tool's own list of slugs are the authority on what exists; this file is a routing policy and will go stale before they do.
- **An agent cannot change the model of the chat it is running in.** The `Action` line is an instruction for the user. If the picker is wrong, say so once and keep working — unless the work is trivial and the picker is on Opus, Sol or Gemini Pro. Then do not start: ask for the switch first, because that mistake bills real money per message.

## Procedure

1. Classify the work by the first row of the table that fits.
2. When launching `Task`, pass the slug from the **Subagent** column. Where that column says `inherit`, omit `model` entirely.
3. Answer with the **Decision** block below. Emit it once per change in the kind of work. If the kind of work has not changed since the last block, emit nothing and carry on.
4. Do not switch models mid-task unless the user asks, or the current one has disappeared from the picker.

## Table (first match wins)

| If the work is… | Picker | Pool | Subagent (`model`) |
|---|---|---|---|
| Rename, lint, CSS, debugging, tests, everyday implementation — mechanical, however many files it touches | Composer 2.5 Fast | Cursor | `composer-2.5-fast` |
| Long-running agent, deploy, wiring an integration up, investigation, CI | Grok 4.6 | Cursor | `cursor-grok-4.6-xhigh` |
| Exploring, a single lookup, cheap grep, or "you pick" | Auto Cost | Auto | `composer-2.5-fast` |
| Planning, design, review, adjudication, weighing trade-offs | GPT-5.6 Sol | Other | `gpt-5.6-sol-medium` |
| Writing new code against a dense third-party API or SDK you do not know by heart (Cloudflare, Stripe, Expo…) | GPT-5.6 Terra, or Grok 4.6 if Terra is absent | Other / Cursor | `inherit` — Terra has no Task slug |
| Adversarial review, critical security, access control, secrets | Claude Opus 5 | Other | `claude-opus-5-thinking-high` |

## Tie-breaks

- **Code now or a decision?** Code → Composer or Grok. A decision or a design → Sol.
- **Deploying or wiring up an existing integration** is the Grok row, not the Terra row. Terra is for writing new code against an API whose shape you would otherwise guess at.
- **A task that spans several rows** takes the row of what it *ends* in: "audit the policies, then write the migration" ends in a migration, so the picker is Composer. Each phase still gets its own subagent slug — the audit goes to Opus even though the chat is on Composer.

## When the table does not apply

- **The user names a model that is not in the picker.** Do not use the name and do not silently upgrade. Say in one line that it is not enabled on this account, then route the work by the table and emit the block for that model instead. If the message names a model and no work at all — "use Gemini 3.1 Pro", full stop — there is nothing to classify: say it is not enabled and ask what the work is. The row follows the work, never the model that was asked for, so do not guess one just to have something to emit.
- **The user asks for Claude Fable 5.** Availability first: if it is not in the picker, it is unavailable like any other absent model and the rule above applies — an explicit request cannot conjure a model the account does not have. If it is there, honour the request, because it is the user's account: bill it to Other, and say once that it costs roughly twice Opus and retains data, so the choice is informed rather than accidental. That is why it is off by default, not a veto.
- **Codex CLI, not Cursor.** Deliberately out of scope: this skill routes Pro Plus pools, which Codex does not have. Say so in one line, leave the choice to `~/.codex/config.toml`, and emit no Decision block.

## Subagents

Default: omit `model`, which inherits the parent's.

Overrides:

- explore, grep, finding files → `composer-2.5-fast` (preferred: Cursor pool) or `gpt-5.6-luna-medium`
- review, adjudication → `gpt-5.6-sol-medium` or `cursor-grok-4.6-xhigh`
- security → `claude-opus-5-thinking-high`
- implementation → `inherit`

If the user asks for a subagent model that is not on the tool's list, do not substitute one. Name the ones that are available — read them off the `Task` tool's own description, which is authoritative and current, rather than off the table above — and launch with `inherit`.

## Decision block

```text
Model: <picker name>
Pool: Cursor | Other | Auto
Why: <one line>
Action: already on it | switch the picker to <name> | subagent model=<slug>
```

`Action` may carry both halves when they differ, as in `Auto Cost in the picker; subagent model=composer-2.5-fast`.

Worked cases, including the awkward ones: [examples.md](examples.md)

A condensed always-on version of these criteria lives in `model-routing.mdc`.
