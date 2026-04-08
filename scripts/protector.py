from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Tuple
import re


URL_RE = re.compile(r"https?://\S+")
PATH_RE = re.compile(r"(?:[A-Za-z]:\\[^\s]+|(?:/[\w.\-]+)+)")
INLINE_CODE_RE = re.compile(r"`[^`]+`")
COMMAND_RE = re.compile(r"\b(?:git|docker|python|pip|npm|node|bash|chmod|chown|ssh|scp|mysql)\b[^\n]*")
MATH_RE = re.compile(r"(\$[^$]+\$|\\\([^)]+\\\)|\\\[[^\]]+\\\])")
XML_ENTITY_RE = re.compile(r"&(?:lt|gt|amp|quot|apos);")
REF_RE = re.compile(r"\[[0-9]+\]|\([A-Z][A-Za-z]+,\s*\d{4}\)")


@dataclass
class ProtectedSpan:
    placeholder: str
    original: str
    kind: str


@dataclass
class ProtectionResult:
    text: str
    spans: List[ProtectedSpan] = field(default_factory=list)


class TextProtector:
    def __init__(self) -> None:
        self._counter = 0

    def _next_placeholder(self, kind: str) -> str:
        self._counter += 1
        return f"{{{{{kind}_{self._counter:05d}}}}}"

    def protect(self, text: str) -> ProtectionResult:
        spans: List[ProtectedSpan] = []

        def replace_pattern(source: str, pattern: re.Pattern, kind: str) -> str:
            def repl(match: re.Match) -> str:
                original = match.group(0)
                placeholder = self._next_placeholder(kind)
                spans.append(ProtectedSpan(placeholder=placeholder, original=original, kind=kind))
                return placeholder
            return pattern.sub(repl, source)

        protected = text
        protected = replace_pattern(protected, XML_ENTITY_RE, "ENTITY")
        protected = replace_pattern(protected, URL_RE, "URL")
        protected = replace_pattern(protected, PATH_RE, "PATH")
        protected = replace_pattern(protected, INLINE_CODE_RE, "INLINE_CODE")
        protected = replace_pattern(protected, MATH_RE, "MATH")
        protected = replace_pattern(protected, REF_RE, "REFERENCE")
        protected = replace_pattern(protected, COMMAND_RE, "COMMAND")

        return ProtectionResult(text=protected, spans=spans)

    @staticmethod
    def restore(text: str, spans: List[ProtectedSpan]) -> str:
        restored = text
        for span in spans:
            restored = restored.replace(span.placeholder, span.original)
        return restored