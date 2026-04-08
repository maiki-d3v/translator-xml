# WordprocessingML notes

Use this reference for `w:` XML from Microsoft Word or `.docx` package parts.

## Common risks

- Reader-facing text is often fragmented across multiple `w:r` runs.
- Bookmarks, hyperlinks, field codes, and revision markup can interrupt sentences.
- Whitespace handling may depend on `xml:space` and run boundaries.

## Guidance

- Translate text in `w:t` nodes while preserving surrounding structure.
- Preserve `w:r`, `w:rPr`, bookmarks, comments, hyperlinks, and field-code containers unless the user explicitly requests structural cleanup.
- Preserve tabs, breaks, numbering markers, and tracked-change wrappers.
- Avoid merging runs unless the workflow explicitly rebuilds them safely.

## Checklist

- No bookmark IDs or relationship references changed
- No field codes translated
- No inline formatting lost
- Output remains valid XML and still matches the package structure
