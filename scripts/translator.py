from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Optional

from cache import TranslationCache


MASTER_PROMPT = """
You are a professional academic translator specialising in technical textbooks in computational logic,
artificial intelligence, and symbolic artificial intelligence.

Translate from Spanish into international academic English (British English).

Rules:
- Preserve meaning with high fidelity
- Keep terminology consistent
- Use academic but accessible wording for undergraduate students
- Do not add information
- Do not remove information
- Preserve all placeholders exactly as written
- Do not alter code, URLs, references, file paths, commands, identifiers, or mathematical notation
- Return only the translated text
""".strip()


@dataclass
class TerminologyMemory:
    preferred_terms: Dict[str, str] = field(default_factory=dict)


class TranslatorBackend:
    """
    Replace this class with your actual OpenClaw / LLM adapter.
    """

    def translate_text(self, text: str, prompt: str) -> str:
        raise NotImplementedError("Implement translate_text() with your OpenClaw backend.")


class PassthroughTranslatorBackend(TranslatorBackend):
    """
    Safe stub for testing the pipeline without an LLM.
    """

    def translate_text(self, text: str, prompt: str) -> str:
        return text


class XMLTranslationEngine:
    def __init__(
        self,
        backend: TranslatorBackend,
        terminology: Optional[TerminologyMemory] = None,
        cache: Optional[TranslationCache] = None,
    ) -> None:
        self.backend = backend
        self.terminology = terminology or TerminologyMemory()
        self.cache = cache

    def build_prompt(self) -> str:
        glossary_lines = []
        if self.terminology.preferred_terms:
            glossary_lines.append("Terminology memory:")
            for source, target in self.terminology.preferred_terms.items():
                glossary_lines.append(f"- {source} -> {target}")

        glossary_block = "\n".join(glossary_lines).strip()
        if glossary_block:
            return f"{MASTER_PROMPT}\n\n{glossary_block}"
        return MASTER_PROMPT

    def translate(self, text: str) -> str:
        if self.cache:
            cached = self.cache.get(text)
            if cached is not None:
                return cached

        prompt = self.build_prompt()
        translated = self.backend.translate_text(text, prompt)

        if self.cache:
            self.cache.set(text, translated)

        return translated
