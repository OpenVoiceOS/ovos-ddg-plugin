# ovos-ddg-plugin

DuckDuckGo Instant Answer plugin for OpenVoiceOS.
It registers a retrieval engine (`ovos-ddg-plugin`) and a toolbox (`ovos-ddg-tools`).

## Map

| Path | Content |
| :--- | :--- |
| `ovos_ddg_plugin/__init__.py` | All the code: engine, argument and output classes, toolbox |
| `ovos_ddg_plugin/locale/<language>/*.intent` | Question forms for the infobox intents |
| `ovos_ddg_plugin/version.py` | Version. The release workflows write it |
| `tests/test_ddg.py` | Engine, toolbox, region and intent sentence tests |
| `tests/test_default_keyword_extractor.py` | The default keyword extractor resolves and works |
| `docs/` | User pages, and `check_examples.py` |
| `.github/workflows/` | Calls to the `OpenVoiceOS/gh-automations` workflows |

## Commands

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e . pytest
.venv/bin/pytest tests -v --import-mode=importlib   # build-tests.yml
ruff check . --exclude _gh_automations              # lint.yml
python3 docs/check_examples.py                      # docs against the source
```

`build-tests.yml` builds the wheel and runs the tests against it.
`coverage.yml` runs the same tests with coverage of `ovos_ddg_plugin`.
The ruff step of `lint.yml` reports and does not fail the job.

## Rules that a test or a workflow enforces

- An import of the package must not load `ovos_date_parser` (`TestImport`).
- The default keyword extractor must come from a declared dependency
  (`test_default_keyword_extractor.py`).
- The toolbox constructor must accept `config` and `bus` (`TestDuckDuckGoToolbox`).
- A language tag must reach its DuckDuckGo region (`TestFetch`).
- `opm-check.yml` checks the `ovos-ddg-plugin` entry point, its interface and its import.

## Conventions

- Do not edit `version.py`.
- `_load_intents()` reads an intent file only when its name is in the `files` list.
- A change to an intent file needs a sentence in `_INTENT_CASES` in `tests/test_ddg.py`.
- When the code changes, change its page in `docs/` and run the docs check. No workflow runs it.
