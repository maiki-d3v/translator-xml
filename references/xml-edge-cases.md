# XML edge cases

Use this note when the XML contains mixed content or ambiguous translation targets.

## Mixed content

Translate text nodes and tail text without changing child-element order.

Example:

```xml
<p>La <em>lógica</em> simbólica es útil.</p>
```

Translate only reader-facing prose and preserve inline tags exactly:

```xml
<p>Symbolic <em>logic</em> is useful.</p>
```

## Attributes

Translate only attributes clearly intended for human readers, such as `title`, `alt`, `label`, or `summary`.
Do not translate identifiers, link targets, language metadata, or machine-oriented values.

## Entities and character references

Preserve entities and references exactly as they appear unless normalisation is explicitly requested.

## CDATA

Treat CDATA as protected by default. Only translate CDATA if the user explicitly confirms it contains reader-facing prose and that changing it is safe.

## Comments

Leave XML comments unchanged by default.

## Namespaces

Do not alter namespace prefixes, URIs, or qualified names.

## WordprocessingML and fragmented runs

When text is split across multiple runs, preserve run boundaries unless there is a strong reason to rejoin them. See `wordprocessingml.md` for details.
