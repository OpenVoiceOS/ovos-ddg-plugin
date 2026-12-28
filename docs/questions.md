# Questions it matches
<!-- agent-hint
covers: the infobox intents, their sample lines, the infobox labels and the languages
source: ovos_ddg_plugin/locale/, ovos_ddg_plugin/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: docs/answers.md
-->

This page tells you which questions get one infobox field as the answer, and in which languages.
A question that matches no intent can still get an [abstract](answers.md#the-abstract).

## Example

The question `who directed The Godfather` matches the `director` intent.
The name is `The Godfather`.
The engine asks DuckDuckGo for that name, and returns the `director` field of the infobox.

## Languages

The engine uses the intent files that have the same language part as your tag.
"No key" means that `LOCALE_MAPPING` has no entry with that tag.

No DuckDuckGo region is near the language of any "no key" tag in this table.
For these tags, the engine sends no request and gives no answer.
This includes `eu-ES`, `gl-ES` and `kab`, which have intent files.
The [region rule](answers.md#language-and-region) gives the reason.

| Language | Intent files | `LOCALE_MAPPING` region | A sentence that matches `born` |
| :--- | :--- | :--- | :--- |
| `pt-PT` | 79, `pt-PT` | `pt-pt` | `quando nasceu Albert Einstein` |
| `pt-BR` | 79, `pt-PT` | `br-pt` | `quando nasceu Albert Einstein` |
| `es-CO` | 79, `es-ES` | `co-es` | `cuándo nació Albert Einstein` |
| `fr-FR` | 79, `fr-FR` | `fr-fr` | `quand Albert Einstein est-il né` |
| `it-IT` | 79, `it-IT` | `it-it` | `quando è nato Albert Einstein` |
| `de-DE` | 79, `de-DE` | `de-de` | `wann wurde Albert Einstein geboren` |
| `nl-NL` | not supported | `nl-nl` | none |
| `da-DK` | 79, `da-DK` | `dk-da` | `hvornår blev Albert Einstein født` |
| `kab` | 1, `kab` (`author` only) | no key | none |
| `hi-IN` | not supported | no key | none |
| `bn-IN` | not supported | no key | none |
| `mwr` | not supported | no key | none |
| `ca-ES` | 79, `ca-ES` | `ct-ca` | `quan va néixer Albert Einstein` |
| `en-US` | 79, `en-US` | `us-en` | `when was Albert Einstein born` |
| `es-ES` | 79, `es-ES` | `es-es` | `cuándo nació Albert Einstein` |
| `eu-ES` | 79, `eu-ES` | no key | `noiz jaio zen Albert Einstein` |
| `gl-ES` | 79, `gl-ES` | no key | `cando naceu Albert Einstein` |

[Issue #58](https://github.com/OpenVoiceOS/ovos-ddg-plugin/issues/58) lists Danish sentences
that match no intent, match the wrong intent, or give the wrong name.

## Intents

The sample lines come from the `en-US` files.
A part in braces, such as `{person}`, is the name that the engine looks up.
A part such as `(a|b)` accepts any one of its words.
The engine tries the infobox labels from left to right.
It removes a possessive `'s` before the match, so `Darwin's father` and `Darwin father` are the same.

### Person: life

| Intent | Sample line in `en-US` | Infobox keys, in order |
| :--- | :--- | :--- |
| `born` | `when was {person} born` | `born` |
| `died` | `when did {person} die` | `died` |
| `known_for` | `what is {person} famous for` | `known_for` |
| `age_at_death` | `at what age did {person} die` | `age_at_death` |
| `resting_place` | `where is {person} resting place` | `resting_place`, `burial`, `burial_place` |
| `baptised` | `{person} baptism date` | `baptised` |
| `father` | `who is {person} father` | `father` |
| `mother` | `who is {person} mother` | `mother` |
| `children` | `who are {person} children` | `children` |
| `partner` | `who is {person} partner` | `partner`, `partner(s)` |
| `spouse` | `who did {person} marry` | `spouse`, `husband`, `wife` |
| `height` | `how tall is {person}` | `height` |
| `citizenship` | `what is {person} citizenship` | `citizenship` |
| `net_worth` | `what is {person} net worth` | `net_worth`, `wealth` |
| `nickname` | `what is {person} nickname` | `nickname`, `nickname(s)`, `nicknames`, `also_known_as` |
| `age` | `how old is {person}` | `age` |

### Person: work and study

| Intent | Sample line in `en-US` | Infobox keys, in order |
| :--- | :--- | :--- |
| `occupation` | `what does {person} do` | `occupation` |
| `fields` | `what is {person} field of expertise` | `fields` |
| `institutions` | `where did {person} work` | `institutions` |
| `alma_mater` | `what is {person} alma mater` | `alma_mater`, `education` |
| `education` | `where did {person} study` | `education` |
| `thesis` | `what is {person} thesis subject` | `thesis` |
| `doctoral_students` | `who were {person} doctoral students` | `doctoral_students`, `other_academic_advisors`, `notable_students`, `other_notable_students` |
| `notable_work` | `what is {person} most famous work` | `notable_work`, `notable_works`, `works` |
| `notable_awards` | `what is {person} most prestigious award` | `notable_awards`, `awards` |
| `movement` | `what movement did {person} belong to` | `movement`, `style` |
| `religion` | `what is {person} religion` | `religion` |
| `official_website` | `what is {keyword} official website` | `official_website` |
| `years_active` | `when was {person} active` | `years_active`, `active` |

### Person: sport

| Intent | Sample line in `en-US` | Infobox keys, in order |
| :--- | :--- | :--- |
| `sport` | `what sport does {person} play` | `sport` |
| `coached_by` | `who is {person} coach` | `coached_by` |

### Person: politics

| Intent | Sample line in `en-US` | Infobox keys, in order |
| :--- | :--- | :--- |
| `political_party` | `what party does {person} belong to` | `political_party` |
| `predecessor` | `who was {person} predecessor` | `predecessor`, `preceded_by` |
| `successor` | `who was {person} successor` | `successor`, `succeeded_by`, `followed_by` |

### Film and media

| Intent | Sample line in `en-US` | Infobox keys, in order |
| :--- | :--- | :--- |
| `director` | `who directed {movie}` | `director` |
| `starring` | `who stars in {movie}` | `starring` |
| `released` | `when was {movie} released` | `released`, `first_appeared`, `first_release` |
| `running_time` | `what is the running time of {movie}` | `running_time` |
| `budget` | `what was the budget of {movie}` | `budget` |
| `box_office` | `how much did {movie} make at the box office` | `box_office` |
| `produced_by` | `who produced {movie}` | `produced_by`, `producer(s)`, `producers` |
| `written_by` | `{movie} written by who` | `written_by`, `writer(s)`, `writers`, `screenplay` |

### Books

| Intent | Sample line in `en-US` | Infobox keys, in order |
| :--- | :--- | :--- |
| `author` | `who wrote {book}` | `author`, `written_by` |
| `publisher` | `who published {book}` | `publisher`, `publishers` |
| `genre` | `what genre is {movie}` | `genre`, `genres`, `genre(s)` |
| `language` | `{book} language` | `language` |
| `original_title` | `what is the original title of {movie}` | `original_title` |

### Music

| Intent | Sample line in `en-US` | Infobox keys, in order |
| :--- | :--- | :--- |
| `label` | `{artist} record label` | `label`, `record_label`, `music_label` |
| `members` | `who are the members of {group}` | `members`, `band_members`, `lineup`, `current_members` |
| `composers` | `who is the composer of {movie}` | `composers`, `composer`, `music_by` |

### Games and software

| Intent | Sample line in `en-US` | Infobox keys, in order |
| :--- | :--- | :--- |
| `developer` | `who built {software}` | `developer`, `developers` |
| `platforms` | `{software} platforms` | `platforms`, `platform(s)`, `system_requirements` |
| `license` | `what license is {software} under` | `license` |

### Teams, organizations and companies

| Intent | Sample line in `en-US` | Infobox keys, in order |
| :--- | :--- | :--- |
| `founded` | `when was {organization} founded` | `founded`, `launched` |
| `founders` | `who founded {organization}` | `founders`, `founder(s)` |
| `industry` | `what industry is {company} in` | `industry` |
| `ceo` | `who runs {company}` | `ceo` |
| `owner` | `who owns {keyword}` | `owner` |
| `revenue` | `what is {company} revenue` | `revenue` |
| `head_coach` | `who coaches {team}` | `head_coach`, `coach`, `manager` |
| `stadium` | `where is {team} home` | `stadium`, `arena`, `venue`, `ground` |
| `championships` | `what championships has {team} won` | `championships`, `championship_titles`, `titles`, `honours` |
| `number_of_employees` | `how many employees does {company} have` | `number_of_employees`, `employees` |
| `headquarters` | `where are the headquarters of {company}` | `headquarters` |

### Places

| Intent | Sample line in `en-US` | Infobox keys, in order |
| :--- | :--- | :--- |
| `country` | `what country is {place} in` | `country`, `countries` |
| `location` | `where is {place} located` | `location` |
| `elevation` | `what is the elevation of {mountain}` | `elevation` |
| `length` | `what is the length of {place}` | `length` |
| `capital` | `what city is the capital of {place}` | `capital` |
| `population` | `what is the population of {place}` | `population` |
| `area` | `what is the (area\|size) of {place}` | `area` |

### Buildings

| Intent | Sample line in `en-US` | Infobox keys, in order |
| :--- | :--- | :--- |
| `opened` | `{place} completion date` | `opened`, `completed`, `inaugurated`, `built` |
| `designed_by` | `who designed {place}` | `designed_by`, `architect` |

### Nature

| Intent | Sample line in `en-US` | Infobox keys, in order |
| :--- | :--- | :--- |
| `scientific_name` | `{animal} scientific name` | `scientific_name`, `binomial_name`, `latin_name`, `taxon_name` |
| `habitat` | `where does {animal} live` | `habitat`, `range`, `distribution` |
| `diet` | `what does {animal} eat` | `diet` |
| `conservation_status` | `what is {animal} conservation status` | `conservation_status`, `iucn_status`, `status` |

### General

| Intent | Sample line in `en-US` | Infobox keys, in order |
| :--- | :--- | :--- |
| `other_names` | `what are {keyword} other names` | `other_names`, `other_name(s)`, `also_known_as` |
| `inventor` | `who invented {keyword}` | `inventor` |

## Change the intent files

The files are in `ovos_ddg_plugin/locale/<language>/`, with one `<intent>.intent` file for each intent.
Each line is one question form. The engine ignores empty lines and lines that start with `#`.
Add the file name of an added intent to the list in `_load_intents()`.
If DuckDuckGo uses a different label, add it to `FIELD_ALIASES`.
Translations go through OVOS Localize.

---
[← Prev](answers.md) · [Home](index.md) · [Next →](python.md)
