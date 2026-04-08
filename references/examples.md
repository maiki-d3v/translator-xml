# Examples

Use these examples as minimal working patterns for the `translate-xml` skill.

## OpenClaw usage examples

These examples show explicit OpenClaw-style invocations for the skill.

### Example A: Basic command

```text
/translate-xml input/capitulo.xml
```

Expected behaviour:

- translate reader-facing Spanish text into academic British English
- preserve XML structure
- return valid XML
- use Fast mode by default

### Example B: Fast command intent

```text
/translate-xml input/capitulo.xml --fast
```

Expected behaviour:

- prioritise turnaround time
- avoid unnecessary review steps
- deliver a usable translation quickly

### Example C: Full review command

```text
/translate-xml input/capitulo.xml --full-review
```

Expected behaviour:

- perform the translation
- apply stricter review and QA
- spend more time on terminology and consistency

### Example D: Resumable command

```text
/translate-xml input/capitulo.xml --cache output/capitulo.cache.json
```

Expected behaviour:

- save reusable segment translations
- allow interrupted runs to resume efficiently

### Example E: WordprocessingML fragment

```text
/translate-xml input/fragmento-word.xml --full-review
```

Expected behaviour:

- preserve `w:` run structure, bookmarks, and inline formatting
- consult `references/wordprocessingml.md` if needed
- preserve structure conservatively

## Natural-language OpenClaw requests

These examples show the kind of user requests that should also trigger the skill inside OpenClaw.

### Example F: Translate one XML file

User request:

> Traduce este archivo XML del español al inglés académico británico, preservando la estructura y devolviendo XML válido.

### Example G: Fast mode by intent

User request:

> Traduce este XML rápido. No necesito perfección editorial; necesito una versión usable ya.

### Example H: Full review mode by intent

User request:

> Traduce este XML y luego haz una revisión final más estricta de terminología y estilo.

### Example I: WordprocessingML fragment by intent

User request:

> Traduce este fragmento `w:` XML sin romper bookmarks, runs ni formato inline.

## Local CLI examples

## Example 1: Fast translation of one XML file

User request:

> Translate this XML from Spanish into British English and keep the XML valid.

Expected behaviour:

- preserve tags, attributes, and structure
- translate only reader-facing text
- deliver one complete translated XML file
- use Fast mode by default

Suggested command pattern:

```sh
python scripts/main.py input/chapter.xml -o output/chapter.translated.xml
```

## Example 2: Resumable fast run for a large file

User request:

> Translate this chapter quickly. If the run is interrupted, do not start over.

Expected behaviour:

- use translation cache
- keep partial progress reusable
- continue with the same cache file on the next run

Suggested command pattern:

```sh
python scripts/main.py input/chapter.xml -o output/chapter.translated.xml --cache output/chapter.cache.json
```

## Example 3: Fastest possible draft

User request:

> I need the translation now. Do the fastest safe pass.

Expected behaviour:

- prioritise speed
- skip final validation if necessary
- return a draft XML quickly

Suggested command pattern:

```sh
python scripts/main.py input/chapter.xml -o output/chapter.draft.xml --skip-validation
```

## Example 4: Slower final review pass

User request:

> Now do a stricter pass for final delivery.

Expected behaviour:

- keep XML structure intact
- run stricter checks
- preserve terminology and British spelling more carefully

Suggested command pattern:

```sh
python scripts/main.py input/chapter.xml -o output/chapter.final.xml --full-review
```

## Example 5: WordprocessingML fragment

User request:

> Translate this `w:` XML fragment without breaking formatting runs.

Expected behaviour:

- translate `w:t` text content
- preserve run structure, bookmarks, and inline formatting
- avoid structural cleanup unless explicitly requested

Suggested handling:

- consult `references/wordprocessingml.md`
- run the normal pipeline conservatively

## Example 6: Protected technical content inside prose

User request:

> Translate this XML, but do not touch commands, formulas, paths, or URLs.

Expected behaviour:

- preserve commands exactly
- preserve paths and URLs exactly
- translate only explanatory prose around them

Typical protected content:

- `python main.py --input data.xml`
- `/usr/local/share/data.xml`
- `https://example.org/docs`
- `$f(x) = x^2 + 1$

## Example 7: Batch workflow mindset

User request:

> Translate these XML chapters as fast as possible.

Expected behaviour:

- process one file after another without deep editorial commentary
- use the same terminology policy across files
- use caching where repeated segments are likely
- deliver usable translated XML quickly

Suggested approach:

- reuse cache files where appropriate
- prefer throughput over polish in the first pass
- leave final harmonisation for a later pass only if requested
