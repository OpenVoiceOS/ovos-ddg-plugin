# Use from Python
<!-- agent-hint
covers: DuckDuckGoRetrievalEngine constructor, query, get_infobox, get_image, date forms
source: ovos_ddg_plugin/__init__.py, tests/test_ddg.py
generated: no
verify: python3 docs/check_examples.py
see: docs/answers.md, docs/agent-tools.md
-->

This page tells you how to call the engine from your code.
Each method sends requests to DuckDuckGo, so it needs an internet connection.

## Create the engine

```python
from ovos_ddg_plugin import DuckDuckGoRetrievalEngine

engine = DuckDuckGoRetrievalEngine(config={"keyword_extractor": "ovos-rake-keyword-extractor"})
```

`config` is optional.
The constructor loads the intent files of all languages.
Without `lang`, each method reads `lang` from the OpenVoiceOS configuration, with `en-us` as the default.

## Text answers

`query(query, lang=None, k=3)` returns a list of `(answer, score)` tuples.

```python
for answer, score in engine.query("who is Isaac Newton", lang="en-US", k=3):
    print(score, answer)
```

The list is empty when there is no answer.
[How it answers](answers.md) gives the steps and the scores.

## The infobox

`get_infobox(query, lang=None)` returns two values:

- A dictionary of the infobox fields. Each key is the label in lower case, with `_` for each space.
- A list with the text of each related topic. An entry of the response with no `Text` field gives `None`.

```python
infobox, related = engine.get_infobox("Stephen Hawking", lang="en-US")
print(infobox.get("born"))
print(related[:3])
```

The method skips an entry that has no label.
It also skips a `born` or `died` date that it cannot read.

## Images

`get_image(query, lang=None)` returns the image URL of the response, or `None`.

```python
print(engine.get_image("Eiffel Tower", lang="en-US"))
```

A path that starts with `/` gets `https://duckduckgo.com` before it.
The [keyword retry](answers.md#the-request-and-the-keyword-retry) also applies to images.

## Dates

When DuckDuckGo sends `born` or `died` as a timestamp, the engine writes the date in a spoken form.
[chronologia](https://github.com/TigreGotico/chronologia) writes the languages that it supports.
[ovos-date-parser](https://github.com/OpenVoiceOS/ovos-date-parser) writes the other languages.

These are the forms that the tests expect for 8 January 1942:

| Language | Text of `born` |
| :--- | :--- |
| `pt-pt` | quinta-feira, oito de janeiro de mil novecentos e quarenta e dois |
| `fr-fr` | jeudi huit janvier mille neuf cent quarante-deux |
| `de-de` | Donnerstag, achter Januar neunzehnhundertzweiundvierzig |
| `es-es` | jueves, ocho de enero de mil novecientos cuarenta y dos |
| `fi-fi` | torstai kahdeksas tammikuu 1942 |

---
[← Prev](questions.md) · [Home](index.md) · [Next →](agent-tools.md)
