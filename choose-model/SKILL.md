---
name: choose-model
description: Recommend a Cursor model and effort for a task, compare routing costs, or review the Cursor model catalog. Use for explicit selection requests or when an authorized workflow requires a model decision. Skip unrelated tasks.
---

# Choose Model for Cursor

1. Identify the task, target surface (chat or authorized delegation), required tools and user constraints. Skip ordinary work without a routing decision.
2. Apply [routing policy](references/routing-policy.md) across the whole request. Risk takes precedence over routine edits.
3. Discover models on the requested surface first. Use the current Cursor picker for chat and the Task tool’s current supported IDs for delegation. Check the account for pool information. Follow [discovery](references/discovery.md). Read the [fallback catalog](references/model-catalog.md) only if live discovery is unavailable or during maintenance.
4. Apply [cost policy](references/cost-policy.md) to eligible candidates. Respect explicit choices. Never silently substitute or invent an effort level.
5. Give one short decision with tier, model and evidence status or tier alone, effort if applicable, billing pool, reason, cost confidence and next action. Repeat only when the decision changes. See [examples](examples.md).

Selection alone never authorizes launching agents, changing settings, writing files, spending money or switching the current model. Respect host restrictions. Continue authorized work on the current model when suitable. Do not restart completed work.

## Maintenance

Review on request, after 30 days, or when availability changes. Confirm the host list, vendor documentation and account terms separately. If evidence is missing, mark it unknown. Report additions, removals and uncertainty. Only update files during authorized maintenance. Record scope, sources and review date, run regression checks and verify discovery before release.
