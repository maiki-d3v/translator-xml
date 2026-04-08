from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable, Set
import re
import xml.etree.ElementTree as ET


DEFAULT_PROTECTED_TAGS = {
    "code",
    "pre",
    "programlisting",
    "screen",
    "literal",
    "math",
    "equation",
    "formula",
    "script",
    "style",
}

DEFAULT_TRANSLATABLE_ATTRIBUTES = {
    "title",
    "alt",
    "label",
    "caption",
    "summary",
    "prompt",
}

DEFAULT_PROTECTED_ATTRIBUTES = {
    "id",
    "href",
    "src",
    "ref",
    "key",
    "lang",
    "type",
    "role",
    "class",
    "xml:lang",
}


@dataclass
class ClassifierConfig:
    translate_comments: bool = False
    translate_cdata: bool = False
    protected_tags: Set[str] = field(default_factory=lambda: set(DEFAULT_PROTECTED_TAGS))
    translatable_attributes: Set[str] = field(default_factory=lambda: set(DEFAULT_TRANSLATABLE_ATTRIBUTES))
    protected_attributes: Set[str] = field(default_factory=lambda: set(DEFAULT_PROTECTED_ATTRIBUTES))


def _local_name(name: str) -> str:
    if "}" in name:
        return name.rsplit("}", 1)[-1]
    if ":" in name:
        return name.rsplit(":", 1)[-1]
    return name


def is_protected_element(element: ET.Element, config: ClassifierConfig) -> bool:
    return _local_name(element.tag) in config.protected_tags


def is_translatable_element(element: ET.Element, config: ClassifierConfig) -> bool:
    return not is_protected_element(element, config)


def is_translatable_attribute(attr_name: str, attr_value: str, config: ClassifierConfig) -> bool:
    local = _local_name(attr_name)
    if local in config.protected_attributes:
        return False
    if local not in config.translatable_attributes:
        return False
    if not attr_value or not attr_value.strip():
        return False
    if re.fullmatch(r"[A-Za-z0-9_.:/#-]+", attr_value.strip()):
        return False
    return True
