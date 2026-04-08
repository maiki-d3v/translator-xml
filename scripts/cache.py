from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict
import hashlib
import json


@dataclass
class TranslationCache:
    path: Path
    entries: Dict[str, str] = field(default_factory=dict)

    @classmethod
    def load(cls, path: Path) -> "TranslationCache":
        if path.exists():
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    return cls(path=path, entries={str(k): str(v) for k, v in data.items()})
            except Exception:
                pass
        return cls(path=path)

    @staticmethod
    def key_for(text: str) -> str:
        return hashlib.sha256(text.encode("utf-8")).hexdigest()

    def get(self, text: str) -> str | None:
        return self.entries.get(self.key_for(text))

    def set(self, text: str, translated: str) -> None:
        self.entries[self.key_for(text)] = translated

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(self.entries, ensure_ascii=False, indent=2), encoding="utf-8")
