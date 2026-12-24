# How it answers
<!-- agent-hint
covers: order of intent match, infobox and abstract; keyword retry; scores; errors; language and region
source: ovos_ddg_plugin/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: docs/questions.md, docs/python.md
-->

This page tells you what `query()` does with a question, and when it gives no answer.

## The order of the steps

```mermaid
flowchart TD
    Q[question and language] --> M{infobox intent match?}
    M -- yes --> F{field in the infobox?}
    F -- yes --> A[one answer, score 0.9]
    F -- no, next candidate --> F
    F -- no candidate left --> S[search the whole question]
    M -- no --> S
    S --> B{abstract in the response?}
    B -- yes --> C[abstract sentences]
    B -- no --> E[empty list]
```

1. The engine compares the question with the [intent files](questions.md) of the language.
2. For each match, it asks DuckDuckGo for the name in the question.
3. It returns the first infobox field that answers an intent.
4. If no match gives a field, it searches the whole question and returns the abstract.

## The infobox field

The matches are in order of confidence.
Two intents can match the same words.
The infobox then decides: the first intent whose field has a value wins.
The engine asks for each name one time.

DuckDuckGo does not always label a field with the intent name.
The [intent tables](questions.md#intents) give the other labels that the engine tries.
The answer is the value as DuckDuckGo sends it.
The engine changes only the `born` and `died` timestamps, to a [spoken form](python.md#dates).

## The abstract

The engine splits the abstract into sentences.
The first sentence has the score 0.9, and each subsequent sentence has 0.1 less.
`k` sets the largest number of sentences.

## The request and the keyword retry

Each request goes to `https://api.duckduckgo.com` with three parameters: `format=json`, `kl` and `q`.
`kl` is the region, and it is the only language setting of the request.

A response with no abstract does not count, even when it has an infobox or an image.
The engine then does these steps:

1. It loads the [keyword extractor](../README.md#configuration).
2. It takes the keyword with the highest score from the text of the request.
3. It sends a second request with that keyword, and uses the response as it is.

The result of the search is empty in each of these cases:

- The extractor plugin is not installed.
- The extractor does not support the language.
- The extractor finds no keyword.

This retry applies to each search: the question, the name in an intent match, and an image.

## Errors

A network error or an invalid response gives an empty result.
The engine raises no exception for these errors.
The request sets no timeout.

## Language and region

The engine accepts a language tag such as `en-US` or `pt-BR`.

For the intent files, it uses only the language part of the tag.
`en-GB` uses the `en-US` files, and `pt-BR` uses the `pt-PT` files.

For DuckDuckGo, it uses `closest_lang` from `ovos-spec-tools` to find the nearest tag in `LOCALE_MAPPING`.
The table holds the DuckDuckGo regions and is in
[`ovos_ddg_plugin/__init__.py`](../ovos_ddg_plugin/__init__.py).
These are examples that the tests check:

| Tag | `kl` region |
| :--- | :--- |
| `en` | `uk-en` |
| `pt` | `pt-pt` |
| `ja` | `jp-jp` |
| `zh-TW` | `tw-tzh` |
| `es-CU` | `xl-es` |

A tag with no near region gets no request and no answer.
Examples are `hak`, `hi-IN`, `eu-ES`, `gl-ES` and `kab`.
The last three have intent files, but the engine cannot answer in them.

---
[Home](index.md) · [Next →](questions.md)
