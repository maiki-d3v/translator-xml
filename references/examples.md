# Examples

Use these examples as minimal working patterns for the `translate-xml` skill.

## OpenClaw usage examples

These examples show the kind of user requests that should trigger the skill inside OpenClaw.

### Example A: Translate one XML file

User request:

> Traduce este archivo XML del español al inglés académico británico, preservando la estructura y devolviendo XML válido.

### Example B: Fast mode by intent

User request:

> Traduce este XML rápido. No necesito perfección editorial; necesito una versión usable ya.

Expected behaviour:

- trigger `translate-xml`
- use Fast mode by default
- avoid long commentary
- deliver valid XML quickly

### Example C: Full review mode by intent

User request:

> Traduce este XML y luego haz una revisión final más estricta de terminología y estilo.

Expected behaviour:

- trigger `translate-xml`
- perform the translation first
- apply Full review mode because the user explicitly asked for stricter review

### Example D: WordprocessingML fragment

User request:

> Traduce este fragmento `w:` XML sin romper bookmarks, runs ni formato inline.

Expected behaviour:

- trigger `translate-xml`
- consult `references/wordprocessingml.md` if needed
- preserve structure conservatively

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
