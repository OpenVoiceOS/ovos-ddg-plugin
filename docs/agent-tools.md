# Agent tools
<!-- agent-hint
covers: the DuckDuckGoToolbox tools, their arguments, outputs and bus topics
source: ovos_ddg_plugin/__init__.py, tests/test_ddg.py
generated: no
verify: python3 docs/check_examples.py
see: docs/python.md
-->

This page tells you how an agent uses DuckDuckGo through the `ovos-ddg-tools` toolbox.

## Call a tool

```python
from ovos_ddg_plugin import DuckDuckGoToolbox, SearchDuckDuckGoArgs

toolbox = DuckDuckGoToolbox()
output = toolbox.search_ddg(SearchDuckDuckGoArgs(query="Marie Curie birthdate", lang="en-US"))
print(output.result)
```

## The tools

| Tool | Method | Arguments | Output fields |
| :--- | :--- | :--- | :--- |
| `search_duckduckgo` | `search_ddg` | `query`, `lang` | `result` |
| `duckduckgo_infobox` | `ddg_infobox` | `query`, `lang` | `infobox`, `related_topics` |
| `duckduckgo_image` | `ddg_image` | `query`, `lang` | `url` |

`query` is necessary.
`lang` has the default `en-us`. The tools do not read the language of the OpenVoiceOS configuration.

`result` is the first answer of the engine, or an empty string.
`url` is `null` when there is no image.
`duckduckgo_infobox` fails when an entry of the related topics has no `Text` field
([issue #68](https://github.com/OpenVoiceOS/ovos-ddg-plugin/issues/68)).
For such a response, use [`get_infobox`](python.md#the-infobox).

The classes of the arguments and the outputs are:

| Tool | Argument class | Output class |
| :--- | :--- | :--- |
| `search_duckduckgo` | `SearchDuckDuckGoArgs` | `SearchDuckDuckGoOutput` |
| `duckduckgo_infobox` | `DDGInfoboxArgs` | `DDGInfoboxOutput` |
| `duckduckgo_image` | `DDGImageArgs` | `DDGImageOutput` |

## Configuration

`DuckDuckGoToolbox(config=None, bus=None)` gives `config` to its engine.
The one key is [`keyword_extractor`](../README.md#configuration).
The program that loads the toolbox supplies `config`.
Its entry point name is `ovos-ddg-tools`.

## Bus topics

With a `bus`, the toolbox answers these topics.
The handlers are part of the `ToolBox` class of
[ovos-plugin-manager](https://github.com/OpenVoiceOS/ovos-plugin-manager).

| Topic | Data of the request | Reply |
| :--- | :--- | :--- |
| `ovos.persona.tools.discover` | none | `ovos.persona.tools.discover.response` with `tools` and `toolbox_id` |
| `ovos.persona.tools.call` | `toolbox_id`, `name`, `kwargs` | `ovos.persona.tools.call.response` with `result` or `error`, and `toolbox_id` |
| `ovos.persona.tools.ovos-ddg-tools.call` | `name`, `kwargs` | the topic with `.response` added |

The `ovos.persona.tools.call` topic needs `ovos-plugin-manager` 3.0.1a1 or a later release.

For the programs that load toolboxes, see the manual page
[Agent Tool Plugins](https://openvoiceos.github.io/beta-technical-manual/tool-plugins/).

---
[← Prev](python.md) · [Home](index.md)
