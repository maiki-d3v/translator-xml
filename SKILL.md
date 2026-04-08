---
name: translate-xml
description: Translate XML documents from Spanish into publication-ready international academic English (British), preserving XML structure, tags, attributes, references, technical meaning, pedagogical intent, and formatting as faithfully as possible. Use for textbook chapters, technical manuals, educational content, WordprocessingML fragments, and other structured XML where only reader-facing text should be translated and the final deliverable must remain valid XML.
---

# Translate XML

Translate Spanish XML content into publication-ready academic British English without breaking XML structure.

## Fast mode

Use Fast mode by default unless the user explicitly asks for a polished editorial pass.

Fast mode means:

- Prioritise delivering a complete translation quickly over pursuing marginal stylistic refinements.
- Avoid slow, exhaustive pre-analysis unless the file is clearly malformed.
- Prefer one strong translation pass plus a minimal structural check.
- Skip commentary, notes, and ambiguity reports unless the user asks for them.
- Process large files in chunks or batches and keep moving.
- Resume from partial progress instead of restarting large jobs from scratch.
- When there is a trade-off between polish and turnaround time, choose fast, faithful, structurally safe output.

## Full review mode

Use this only when the user explicitly asks for final polishing, terminology harmonisation, or deeper QA.

Full review mode may include:

- stricter terminology review
- British spelling harmonisation
- ambiguity notes
- consistency checks across distant sections
- extra validation beyond basic XML safety

## Execute the workflow

1. Inspect only what is needed to avoid structural breakage.
2. Separate reader-facing prose from protected machine-readable content.
3. Translate approved text segments in the most direct safe pass possible.
4. Preserve mixed content safely, including inline tags and tail text.
5. Return valid XML with the original structure intact.
6. Run only essential checks unless the user requests Full review mode.

## Apply the core rules

- Preserve all tags, namespaces, attributes, IDs, references, ordering, and hierarchy unless the user explicitly requests structural edits.
- Translate only reader-facing Spanish text.
- Do not translate tag names, attribute names, identifiers, URLs, file paths, filenames, code, formulas, commands, citation keys, or other machine-readable values.
- Preserve inline markup, lists, tables, captions, notes, warnings, examples, numbering, and cross-references.
- Maintain technical precision, pedagogical intent, and consistent terminology.
- Use natural academic British English.

## Translate these by default

Treat these as usually translatable when they contain reader-facing prose:

- text nodes
- tail text
- captions, labels, notes, warnings, summaries, and footnotes
- paragraph and heading content
- table cell content
- selected prose-like attributes such as `title`, `alt`, `label`, or `summary` when clearly intended for readers

For edge cases, consult `references/xml-edge-cases.md`.

## Protect these by default

Treat these as non-translatable unless the user explicitly says otherwise:

- tag names and attribute names
- IDs, keys, enums, references, and link targets
- URLs, paths, filenames, commands, flags, and code
- equations, formulas, symbolic notation, and bibliographic keys
- machine-readable attributes such as `id`, `href`, `src`, `ref`, `key`, `lang`, `type`, or similar metadata fields

## Write in this style

- Write as if the source had originally been authored in strong academic English, but do not over-edit for elegance at the expense of speed.
- Prefer clear undergraduate-level textbook prose over literal calques.
- Preserve established technical terminology consistently.
- Keep units, symbols, and notation unchanged unless grammar requires surrounding adjustments.
- If a passage is ambiguous, choose the most conservative technically sound rendering and continue without stopping the workflow unless the user requests review notes.

Consult `references/terminology-policy.md` when terminology decisions need to be made explicitly or documented.

## Use the bundled scripts when automation helps

The `scripts/` directory contains a lightweight XML-translation pipeline for fast local translation and validation.

- `scripts/main.py` orchestrates parsing, classification, protection, translation, caching, and validation.
- `scripts/classifier.py` decides what is translatable and what must stay protected.
- `scripts/protector.py` shields URLs, paths, code-like strings, math, entities, and references before translation.
- `scripts/translator.py` defines the translation backend contract, terminology memory, and cache-aware translation flow.
- `scripts/cache.py` stores reusable segment translations for resumable fast runs.
- `scripts/validator.py` checks XML well-formedness and unresolved placeholders.

Treat this pipeline as a safe scaffold, not as the only valid implementation. Replace the passthrough backend with the actual translation backend when needed. For large files, favour batching, chunking, resumable passes, and translation caching over monolithic all-or-nothing runs.

### Fast CLI patterns

Use these patterns when speed matters:

- Default fast run: `python scripts/main.py input.xml -o output.xml`
- Resumable run with explicit cache: `python scripts/main.py input.xml -o output.xml --cache output.cache.json`
- Fastest possible pass: `python scripts/main.py input.xml -o output.xml --skip-validation`
- Slower stricter pass: `python scripts/main.py input.xml -o output.xml --full-review`

## Meet the output requirements

- Return valid XML.
- Do not wrap the XML in markdown fences unless requested.
- Keep the original structure as intact as possible.
- Preserve numbering, labels, references, and inline formatting.

## Run the review checklist

In Fast mode, verify only what is essential:

- only translatable text was translated
- no tags, attributes, or identifiers were altered unintentionally
- mixed content remains correctly ordered
- the XML is well-formed and structurally faithful

Run stricter terminology and style QA only in Full review mode.

## Read references only when needed

- `references/examples.md` for concrete usage patterns, fast runs, resumable runs, and review passes
- `references/xml-edge-cases.md` for mixed content, attributes, entities, CDATA, comments, and inline markup
- `references/terminology-policy.md` for editorial and terminology conventions
- `references/wordprocessingml.md` for Microsoft Word XML (`w:`) documents with fragmented runs, bookmarks, and inline formatting
