# choose-model examples

## The ordinary cases

### Everyday implementation

**Request:** "fix the lint errors in ClientView and add the test."

```text
Model: Composer 2.5 Fast
Pool: Cursor
Why: an edit plus a test, mechanical
Action: switch the picker to Composer 2.5 Fast
```

A codebase-wide rename lands here too. What sends work to Grok is how long and how open-ended it runs, not how many files it touches.

### Long-running agent, deploy

**Request:** "deploy the console behind Access and verify the 302."

```text
Model: Grok 4.6
Pool: Cursor
Why: multi-step deploy, Cloudflare, verification
Action: already on it
```

Shell or explore subagent: `composer-2.5-fast`.

### Planning and review

**Request:** "monorepo or separate repos? argue both sides."

```text
Model: GPT-5.6 Sol
Pool: Other
Why: adjudication and trade-offs, no code
Action: switch the picker to GPT-5.6 Sol
```

Review subagent: `gpt-5.6-sol-medium`.

### Dense third-party work

**Request:** "implement the Cloudflare Access binding from scratch against the current API."

```text
Model: GPT-5.6 Terra
Pool: Other
Why: new code against a dense SDK
Action: switch the picker to GPT-5.6 Terra; if it is absent, Grok 4.6
```

Subagent: `inherit`. There is no Terra slug, and inventing one is the exact mistake the skill exists to prevent.

### Cheap exploration

**Request:** "where does spa-session get hydrated?"

```text
Model: Auto Cost
Pool: Auto
Why: a single lookup
Action: Auto Cost in the picker; subagent model=composer-2.5-fast
```

### Security

**Request:** "check that the console never leaks service_role and is never published without Access."

```text
Model: Claude Opus 5
Pool: Other
Why: adversarial review, secrets, access control
Action: switch the picker to Claude Opus 5
```

Subagent: `claude-opus-5-thinking-high`.

## The awkward cases

### A trivial request while the picker sits on Opus

**Request:** "change the button colour to teal."

```text
Model: Composer 2.5 Fast
Pool: Cursor
Why: CSS, and Opus bills per message for it
Action: switch the picker to Composer 2.5 Fast
```

Do not start the edit first. This is the one case where the answer is to stop and wait for the switch, because every message spent here is charged against the capped pool for nothing.

### A model that is not in the picker

**Request:** "use Gemini 3.1 Pro for this refactor."

Say in one line that it is not enabled on this account. Do not borrow the name, and do not quietly upgrade to something dearer. Then route the actual work — here there is some, a refactor:

```text
Model: Composer 2.5 Fast
Pool: Cursor
Why: a refactor is mechanical, whatever model was asked for
Action: switch the picker to Composer 2.5 Fast
```

Had the message been "use Gemini 3.1 Pro" and nothing more, there would be no work to route and therefore no block to emit: say it is not enabled, and ask what the work is.

### An explicit request for Claude Fable 5

**Request:** "use Claude Fable 5 for this."

Honour it — it is the user's account — but say the two facts that make it a choice rather than an accident: roughly twice the cost of Opus, and it retains data.

```text
Model: Claude Fable 5
Pool: Other
Why: explicitly requested, overriding the default prohibition
Action: switch the picker to Claude Fable 5
```

### A task that changes shape halfway

**Request:** mid-implementation on Composer, the user asks about architecture trade-offs, then wants the coding to continue.

Two blocks, one per change in the kind of work: Sol when the question arrives, Composer again when the coding resumes. Both are earned, because the kind of work changed twice. What would be noise is a block on the message *after* that, still implementation, kind unchanged.

### A task with two phases

**Request:** "audit the RLS policies for privilege escalation, then write the migration that fixes them."

```text
Model: Composer 2.5 Fast
Pool: Cursor
Why: it ends in a migration; the audit rides a subagent
Action: switch the picker to Composer 2.5 Fast; subagent model=claude-opus-5-thinking-high for the audit
```

The picker follows whatever the task ends in, and each phase still gets the slug its own row calls for.

### Codex CLI

The table does not apply. Say so in one line, point at `~/.codex/config.toml`, and emit no Decision block.

## What not to do

| Request | Do not |
|---|---|
| "rename the `userId` prop" | reach for Opus, Sol, Gemini Pro or Fable 5 |
| "pick the model for this CSS" | spend the Other Models pool |
| Task `model: gpt-5.6-terra` | pass a slug that does not exist |
| "use <model not in the picker>" | substitute a pricier one without saying so |
