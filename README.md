# choose-model

A Cursor Agent Skill that decides **which model to use for each task** on a Pro Plus account, and which `model` slug to hand to a `Task` subagent.

It exists because of a concrete problem: Pro Plus has two spending pools —**Cursor Models**, generous, and **Other Models**, capped monthly— and it is very easy to burn the expensive one on work that never needed it. A rename does not deserve Opus. An architecture call is not made well by the cheapest model. The skill turns that judgement into a first-match-wins table instead of leaving it to whatever you feel like in the moment.

## What is here

| File | Purpose |
|---|---|
| `choose-model/SKILL.md` | The skill: procedure, routing table, prohibitions, answer format |
| `choose-model/examples.md` | Six worked cases, from a lint fix to a security review |
| `model-routing.mdc` | A short always-on rule, if you would rather have the criteria in context without invoking the skill |

## Install

Copy the skill directory into your project or your profile:

```bash
# per project
cp -r choose-model .cursor/skills/

# or for every project
cp -r choose-model ~/.cursor/skills/
```

If you also want the always-on rule:

```bash
cp model-routing.mdc .cursor/rules/
```

Restart Cursor and ask "which model should I use for this?", or name the skill directly.

## How it answers

```text
Model: Composer 2.5 Fast
Pool: Cursor
Why: an edit plus a test, across few files
Action: switch the picker to Composer 2.5 Fast
```

An agent **cannot** change the model of the chat it is running in, so the `Action` line is an instruction for you, not something the agent will do by itself. Where it does decide on its own is when launching subagents: there it passes the slug directly.

## Adapting it

Model names and `Task` slugs change over time, and the ones here are the ones that existed in the picker when this was written. Adjust the table in `SKILL.md` to whatever you have enabled before relying on it: the skill's own golden rule is never to name a model that is not in the picker.

## License

MIT.
