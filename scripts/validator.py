from __future__ import annotations

from dataclasses import dataclass, field
from typing import List
import xml.etree.ElementTree as ET


@dataclass
class ValidationResult:
    valid: bool
    errors: List[str] = field(default_factory=list)


def validate_well_formed_xml(xml_text: str) -> ValidationResult:
    try:
        ET.fromstring(xml_text)
        return ValidationResult(valid=True)
    except ET.ParseError as exc:
        return ValidationResult(valid=False, errors=[f"Malformed XML after translation: {exc}"])


def ensure_no_placeholders_remain(xml_text: str) -> ValidationResult:
    if "{{" in xml_text or "}}" in xml_text:
        return ValidationResult(valid=False, errors=["Unrestored placeholders remain in output XML."])
    return ValidationResult(valid=True)


def combine_results(*results: ValidationResult) -> ValidationResult:
    errors = []
    valid = True
    for result in results:
        if not result.valid:
            valid = False
            errors.extend(result.errors)
    return ValidationResult(valid=valid, errors=errors)