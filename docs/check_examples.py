#!/usr/bin/env python3
"""Compare the README and docs/ with the source files. Standard library only.

The package is never imported. Source and test files are read as text or AST.
"""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PKG = ROOT / "ovos_ddg_plugin"

NOT_RUN = [
    "python blocks that call DuckDuckGo (network); only their names and keywords are checked",
    "`uv pip install` lines (network)",
    "bus topic names and the ovos-plugin-manager and ovos-persona versions (other repositories)",
]

errors = []
checked = []


def fail(message):
    errors.append(message)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


SOURCE = read("ovos_ddg_plugin/__init__.py")
TREE = ast.parse(SOURCE)
TESTS = ast.parse(read("tests/test_ddg.py"))
CLASSES = {n.name: n for n in TREE.body if isinstance(n, ast.ClassDef)}


def method(class_name, name, tree_classes=CLASSES):
    return next(n for n in tree_classes[class_name].body
                if isinstance(n, ast.FunctionDef) and n.name == name)


def assigned(node, name):
    """The literal value that `name` gets inside `node`."""
    for n in ast.walk(node):
        target = None
        if isinstance(n, ast.AnnAssign):
            target = n.target
        elif isinstance(n, ast.Assign):
            target = n.targets[0]
        if isinstance(target, ast.Name) and target.id == name:
            return ast.literal_eval(n.value)
    raise LookupError(name)


def tables(text):
    """All markdown tables of `text`, as lists of rows without the header."""
    out, rows = [], []
    for line in text.splitlines() + [""]:
        if line.startswith("|"):
            rows.append([c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]])
        elif rows:
            out.append([rows[0]] + rows[2:])
            rows = []
    return out


def table(text, *header):
    found = [t[1:] for t in tables(text) if tuple(t[0][:len(header)]) == header]
    if not found:
        fail(f"table not found: {header}")
    return [row for t in found for row in t]


def code(cell):
    return cell.strip("`").replace("\\|", "|")


def compare(what, got, expected):
    checked.append(what)
    if got != expected:
        fail(f"{what}: page has {got!r}, source has {expected!r}")


FILES = [name.removesuffix(".intent") for name in assigned(method("DuckDuckGoRetrievalEngine", "_load_intents"), "files")]
ALIASES = assigned(CLASSES["DuckDuckGoRetrievalEngine"], "FIELD_ALIASES")
REGIONS = assigned(CLASSES["DuckDuckGoRetrievalEngine"], "LOCALE_MAPPING")
DEFAULT_EXTRACTOR = re.search(r'self\.config\.get\("keyword_extractor"\) or "([^"]+)"', SOURCE).group(1)

# README: entry points, configuration
readme = read("README.md")
project = tomllib.loads(read("pyproject.toml"))["project"]
expected = {name: (group, target.split(":")[1])
            for group, entries in project["entry-points"].items() for name, target in entries.items()}
got = {code(r[0]): (code(r[1]), code(r[2])) for r in table(readme, "Entry point", "Group", "Class")}
compare("README entry points", got, expected)
got = {code(r[0]): code(r[1]) for r in table(readme, "Key", "Default")}
compare("README config keys", got, {"keyword_extractor": DEFAULT_EXTRACTOR})
persona = json.loads(re.search(r"```json\n(.*?)```", readme, re.S).group(1))
retrieval = next(iter(project["entry-points"]["opm.agents.retrieval"]))
compare("README persona handlers", persona["handlers"], [retrieval])
compare("README persona block", persona[retrieval], {"keyword_extractor": DEFAULT_EXTRACTOR})

# index: number of intents
number = re.search(r"\*\*(\d+) infobox intents\*\*", read("docs/index.md"))
compare("index intent count", int(number.group(1)) if number else None, len(FILES))

# questions: intent tables
questions = read("docs/questions.md")
rows = table(questions, "Intent", "Sample line in `en-US`", "Infobox keys, in order")
compare("intent names", sorted(code(r[0]) for r in rows), sorted(FILES))
for intent_cell, sample_cell, keys_cell in rows:
    intent = code(intent_cell)
    if intent not in FILES:
        continue
    lines = (PKG / "locale" / "en-US" / f"{intent}.intent").read_text(encoding="utf-8").splitlines()
    if code(sample_cell) not in lines:
        fail(f"sample line of {intent} is not in the en-US file: {code(sample_cell)}")
    keys = [intent]
    keys += [k for k in ALIASES.get(intent, []) if k not in keys and " " not in k]
    compare(f"infobox keys of {intent}", [code(k) for k in keys_cell.split(", ")], keys)

# questions: language table
def matches(sentence, template):
    """True when `sentence` is one form of an intent file line."""
    pattern = ""
    for part in re.split(r"(\([^)]*\)|\[[^\]]*\]|\{[a-z_]+\})", template.strip()):
        if part.startswith("("):
            pattern += "(?:" + "|".join(map(re.escape, part[1:-1].split("|"))) + ")"
        elif part.startswith("["):
            pattern += "(?:" + re.escape(part[1:-1]) + ")?"
        elif part.startswith("{"):
            pattern += ".+"
        else:
            pattern += re.escape(part)
    return re.fullmatch(pattern, sentence, re.I) is not None


locales = {p.name: sorted(f.stem for f in p.glob("*.intent")) for p in (PKG / "locale").iterdir() if p.is_dir()}
by_base = {name.split("-")[0]: name for name in locales}
rows = table(questions, "Language", "Intent files", "`LOCALE_MAPPING` region")
listed = {code(r[0]) for r in rows}
if not set(locales) <= listed:
    fail(f"locales missing from the language table: {sorted(set(locales) - listed)}")
for lang_cell, files_cell, region_cell, sentence_cell in rows:
    lang = code(lang_cell)
    base = lang.split("-")[0]
    folder = by_base.get(base)
    if folder is None:
        wanted = "not supported"
    elif len(locales[folder]) == 1:
        wanted = f"1, `{folder}` (`{locales[folder][0]}` only)"
    else:
        wanted = f"{len(locales[folder])}, `{folder}`"
    compare(f"intent files of {lang}", files_cell, wanted)
    compare(f"region of {lang}", code(region_cell), REGIONS.get(lang, "no key"))
    born = PKG / "locale" / str(folder) / "born.intent"
    if born.is_file():
        checked.append(f"born sentence of {lang}")
        if not any(matches(code(sentence_cell), line)
                   for line in born.read_text(encoding="utf-8").splitlines() if line.strip()):
            fail(f"born sentence of {lang} matches no line of {folder}/born.intent: {code(sentence_cell)}")
    else:
        compare(f"born sentence of {lang}", sentence_cell, "none")

# answers: region examples come from the tests
test_classes = {n.name: n for n in TESTS.body if isinstance(n, ast.ClassDef)}
node = method("TestFetch", "test_languages_reach_their_ddg_region", test_classes)
names = assigned(node, "ddg_regions")
tested = {tag: names[name] for tag, name in assigned(node, "cases")}
tested.update(assigned(method("TestFetch", "test_bare_tag_uses_the_default_region", test_classes), "cases"))
for tag_cell, region_cell in table(read("docs/answers.md"), "Tag", "`kl` region"):
    compare(f"tested region of {code(tag_cell)}", code(region_cell), tested.get(code(tag_cell)))

# python: date forms come from the test
node = method("TestGetInfobox", "test_date_fields_are_spoken_dates", test_classes)
dates = assigned(node, "cases")
for lang_cell, text in table(read("docs/python.md"), "Language", "Text of `born`"):
    compare(f"date form of {code(lang_cell)}", text, dates.get(code(lang_cell), (None,))[0])

# agent tools
fields = {name: [s.target.id for s in node.body if isinstance(s, ast.AnnAssign)] for name, node in CLASSES.items()}
tools = {}
for call in ast.walk(method("DuckDuckGoToolbox", "discover_tools")):
    if isinstance(call, ast.Call) and getattr(call.func, "id", "") == "AgentTool":
        kw = {k.arg: k.value for k in call.keywords}
        tools[kw["name"].value] = (kw["tool_call"].attr, kw["argument_schema"].id, kw["output_schema"].id)
agent = read("docs/agent-tools.md")
got = {code(r[0]): (code(r[1]), [code(c) for c in r[2].split(", ")], [code(c) for c in r[3].split(", ")])
       for r in table(agent, "Tool", "Method")}
compare("tool methods and fields", got, {n: (m, fields[a], fields[o]) for n, (m, a, o) in tools.items()})
got = {code(r[0]): (code(r[1]), code(r[2])) for r in table(agent, "Tool", "Argument class")}
compare("tool classes", got, {n: (a, o) for n, (_, a, o) in tools.items()})


# signatures in prose
def signature(class_name, name):
    args = method(class_name, name).args
    names = [a.arg for a in args.args][1:]
    defaults = [ast.unparse(d) for d in args.defaults]
    plain = len(names) - len(defaults)
    return ", ".join(names[:plain] + [f"{n}={d}" for n, d in zip(names[plain:], defaults)])


python_page = read("docs/python.md")
for name in ("query", "get_infobox", "get_image"):
    checked.append(f"signature of {name}")
    if f"`{name}({signature('DuckDuckGoRetrievalEngine', name)})`" not in python_page:
        fail(f"docs/python.md lacks the signature {name}({signature('DuckDuckGoRetrievalEngine', name)})")
checked.append("signature of DuckDuckGoToolbox")
if f"`DuckDuckGoToolbox({signature('DuckDuckGoToolbox', '__init__')})`" not in agent:
    fail("docs/agent-tools.md lacks the DuckDuckGoToolbox signature")

# python blocks: imported names, method names and keywords
pages = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]
variables = {"engine": "DuckDuckGoRetrievalEngine", "toolbox": "DuckDuckGoToolbox"}
blocks = 0
for page in pages:
    for block in re.findall(r"```python\n(.*?)```", page.read_text(encoding="utf-8"), re.S):
        blocks += 1
        for n in ast.walk(ast.parse(block)):
            if isinstance(n, ast.ImportFrom) and n.module == "ovos_ddg_plugin":
                for alias in n.names:
                    if alias.name not in CLASSES:
                        fail(f"{page.name}: unknown import {alias.name}")
            if not (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                    and isinstance(n.func.value, ast.Name) and n.func.value.id in variables):
                continue
            class_name = variables[n.func.value.id]
            try:
                allowed = {a.arg for a in method(class_name, n.func.attr).args.args[1:]}
            except StopIteration:
                fail(f"{page.name}: {class_name} has no method {n.func.attr}")
                continue
            for k in n.keywords:
                if k.arg not in allowed:
                    fail(f"{page.name}: {n.func.attr} has no argument {k.arg}")
checked.append(f"{blocks} python blocks")

print(f"compared {len(checked)} items: {len(FILES)} intents, {len(locales)} locales, "
      f"{len(tools)} tools, {len(project['entry-points'])} entry point groups, {blocks} python blocks")
for item in NOT_RUN:
    print(f"NOT_RUN: {item}")
for error in errors:
    print(f"DIFF: {error}")
print(f"differences: {len(errors)}")
sys.exit(1 if errors else 0)
