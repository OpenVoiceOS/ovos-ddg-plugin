# ovos-ddg-plugin
<!-- agent-hint
covers: what the plugin does, install, persona configuration, one Python call, links to docs/
source: pyproject.toml, ovos_ddg_plugin/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

[![PyPI](https://img.shields.io/pypi/v/ovos-ddg-plugin)](https://pypi.org/project/ovos-ddg-plugin/)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue)](LICENSE)

This [OpenVoiceOS](https://openvoiceos.org) plugin answers factual questions with the DuckDuckGo Instant Answer API.
It needs no API key.
It needs an internet connection.
It sends your question, or a name or keyword from it, to `api.duckduckgo.com`.

The package registers two plugins:

| Entry point | Group | Class | Use |
| :--- | :--- | :--- | :--- |
| `ovos-ddg-plugin` | `opm.agents.retrieval` | `DuckDuckGoRetrievalEngine` | A persona handler that answers a question |
| `ovos-ddg-tools` | `opm.agents.toolbox` | `DuckDuckGoToolbox` | Three tools for an agent |

## Install

```bash
uv pip install --prerelease=allow ovos-ddg-plugin
```

The flag is necessary because the plugin depends on prereleases of `ovos-plugin-manager` and `chronologia`.
Install the package in the environment that runs your persona, then restart OpenVoiceOS.

The PyPI package `ovos-ddg-solver-plugin` is a separate package.
Import this plugin from `ovos_ddg_plugin`.

## Configuration

A persona uses the engine as a handler.
This needs `ovos-persona` 0.8.0a1 or a later release:

```bash
uv pip install --prerelease=allow ovos-persona
```

Save this file as `~/.config/ovos_persona/duckduckgo.json`:

```json
{
  "name": "DuckDuckGo",
  "handlers": ["ovos-ddg-plugin"],
  "ovos-ddg-plugin": {
    "keyword_extractor": "ovos-rake-keyword-extractor"
  }
}
```

The `ovos-ddg-plugin` block is optional.
The plugin reads one key from it:

| Key | Default | Effect |
| :--- | :--- | :--- |
| `keyword_extractor` | `ovos-rake-keyword-extractor` | The `opm.keywords` plugin that finds a keyword when a search gets no abstract |

The default extractor comes with the `RAKEkeywords` package, which this plugin installs.
The caller sets the language of each question.
Without one, the engine reads `lang` from the OpenVoiceOS configuration, and uses `en-us` when it is not set.

## Example

```python
from ovos_ddg_plugin import DuckDuckGoRetrievalEngine

engine = DuckDuckGoRetrievalEngine()
for answer, score in engine.query("when was Stephen Hawking born", lang="en-US", k=3):
    print(score, answer)
```

The question matches the `born` intent.
When DuckDuckGo returns that field, the result is one answer with the score `0.9`.
If not, the result holds up to `k` sentences of the abstract.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [How it answers](docs/answers.md) | The path from a question to an answer, and the language rules |
| [Questions it matches](docs/questions.md) | The infobox intents and the languages that have them |
| [Use from Python](docs/python.md) | The three methods of the engine |
| [Agent tools](docs/agent-tools.md) | The three tools, their arguments and the bus topics |
| [Agent plugins reference](https://openvoiceos.github.io/beta-technical-manual/agent-plugins-reference/) | This plugin in the OVOS technical manual |

## License

Apache 2.0. See [LICENSE](LICENSE).
