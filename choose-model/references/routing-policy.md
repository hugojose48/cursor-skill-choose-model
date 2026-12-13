# Routing policy

Use only for a model choice. No routing intent means inactive. An explicit request without a task needs clarification. Classify all relevant signals using [priority.json](priority.json). A routine test run is mechanical. Writing new tests is implementation. A security review carries both review and security.

Check tiers in this exact order, stopping at the first match.

1. **Critical** covers high consequences, including credentials, access controls, destructive changes and production risk. Require independent verification before relying on the result.
2. **Advanced** covers multi-system diagnosis, unfamiliar APIs and architecture.
3. **Specialized** prioritizes visual or computer interaction.
4. **Standard** covers ordinary implementation, planning, diagnosis and review.
5. **Economy** covers bounded, readily verified work.

Retain required capabilities such as vision at every tier. When no signal fits, ask for the missing task detail. For a combined task use the highest applicable priority across phases. Never downgrade a risky step because the last step is routine. Classify phases separately only for already authorized independent work.

After one reasoning failure with adequate context, move economy to standard or standard/specialized to advanced. At advanced or critical, revisit assumptions and seek independent verification. A timeout, unavailable tool or missing input calls for fixing that issue first. Length alone does not justify escalation.
