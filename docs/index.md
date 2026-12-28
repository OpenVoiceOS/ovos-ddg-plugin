# ovos-ddg-plugin documentation
<!-- agent-hint
covers: entry page, quickstart and reading order
source: ovos_ddg_plugin/__init__.py, ovos_ddg_plugin/locale/en-US/
generated: no
verify: python3 docs/check_examples.py
see: README.md
-->

Ask DuckDuckGo for a fact about a person, a place or a work, and get one short answer.

The plugin has **79 infobox intents**.
An intent is a question form that names one fact, such as a birth date or a capital.

To install the plugin, see the [README](../README.md#install).

## Quickstart

```python
from ovos_ddg_plugin import DuckDuckGoRetrievalEngine

engine = DuckDuckGoRetrievalEngine()
print(engine.query("what is the capital of France", lang="en-US", k=1))
```

The result is a list of `(answer, score)` tuples.
It is empty when DuckDuckGo gives no answer.

## Pages

| Page | What you get there |
| :--- | :--- |
| [How it answers](answers.md) | The path from a question to an answer, and the language rules |
| [Questions it matches](questions.md) | The infobox intents and the languages that have them |
| [Use from Python](python.md) | The three methods of the engine |
| [Agent tools](agent-tools.md) | The three tools, their arguments and the bus topics |
