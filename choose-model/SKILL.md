---
name: choose-model
description: Recommend a Cursor model and effort for a task, compare routing costs, or review the Cursor model catalog. Use for explicit selection requests or when an authorized workflow requires a model decision. Skip unrelated tasks.
---

# Choose Model for Cursor

1. Identify the task, target surface (chat or authorized delegation), required tools and user constraints. Skip ordinary work without a routing decision.
2. Apply [routing policy](references/routing-policy.md) across the whole request. Risk takes precedence over routine edits.
3. Read the [model catalog](references/model-catalog.md). Intersect candidates with current surface availability, allowed overrides, supported effort, required capabilities and user limits. Never infer availability across surfaces. If the picker is inaccessible, recommend a tier and request a current list only if an exact choice is required.
4. Apply [cost policy](references/cost-policy.md). If the preferred model is missing, choose a verified equivalent only when allowed. Never silently replace an explicitly requested model. If none qualify, report the unmet requirement. Use only supported effort levels.
5. Give one short decision with tier, verified model or pending availability, effort if applicable, billing pool, reason, cost confidence and next action. Repeat only when the decision changes. See [examples](examples.md).

Selection alone never authorizes launching agents, changing settings, writing files, spending money or switching the current model. Respect host restrictions. Continue authorized work on the current model when suitable. Do not restart completed work.

## Maintenance

Review on request, after 30 days, or when availability changes. Confirm the host list, vendor documentation and account terms separately. If evidence is missing, mark it unknown. Report additions, removals and uncertainty. Only update files during authorized maintenance. Record scope, sources and review date, run regression checks and verify discovery before release.
