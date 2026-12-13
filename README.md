# Choose Model for Cursor

Draft 0.2.0. Recommend a suitable model for a task with explicit capability, cost and availability checks.

Copy the entire choose-model directory to ~/.cursor/skills/choose-model or .cursor/skills/choose-model. Preserve local customizations first. The optional model-routing.mdc file in .cursor/rules delegates to the skill. Install the skill alongside it.

Start a fresh session and ask “Which model should review access controls and then rename a field?” Expect critical routing without a launch. See [examples](choose-model/examples.md).

Run `python tests/check.py` with Python 3.10+ from the repository root. This checks 15 classified routing cases and 10 [discovery decisions](choose-model/references/discovery.md). Live metadata takes priority. The catalog is optional and advisory when discovery fails. Separately exercise the prompts in a fresh host session and verify classification, actual availability, supported effort and absence of unintended actions. Record observations in MySkills before promotion.

Review the [catalog](choose-model/references/model-catalog.md) monthly. Use [cost evaluation](choose-model/references/cost-policy.md) for authorized benchmarks. Restore the previous directory and restart the host to roll back. See [history](CHANGELOG.md).
