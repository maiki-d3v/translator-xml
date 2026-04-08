from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional
import argparse
import xml.etree.ElementTree as ET

from parser import parse_xml_file
from classifier import (
    ClassifierConfig,
    is_translatable_element,
    is_protected_element,
    is_translatable_attribute,
)
from protector import TextProtector
from translator import XMLTranslationEngine, PassthroughTranslatorBackend, TerminologyMemory
from validator import validate_well_formed_xml, ensure_no_placeholders_remain, combine_results


@dataclass
class RuntimeConfig:
    input_path: Path
    output_path: Path
    translate_comments: bool = False


def translate_text_value(
    text: str,
    engine: XMLTranslationEngine,
    protector: TextProtector,
) -> str:
    protected = protector.protect(text)
    translated = engine.translate(protected.text)
    restored = protector.restore(translated, protected.spans)
    return restored


def process_element(
    element: ET.Element,
    engine: XMLTranslationEngine,
    protector: TextProtector,
    classifier_config: ClassifierConfig,
) -> None:
    protected_element = is_protected_element(element, classifier_config)
    translatable_element = is_translatable_element(element, classifier_config)

    # Translate element text
    if not protected_element and translatable_element and element.text and element.text.strip():
        element.text = translate_text_value(element.text, engine, protector)

    # Translate attributes
    for attr_name, attr_value in list(element.attrib.items()):
        if is_translatable_attribute(attr_name, attr_value, classifier_config):
            element.attrib[attr_name] = translate_text_value(attr_value, engine, protector)

    # Recurse into children
    for child in list(element):
        process_element(child, engine, protector, classifier_config)

        # Translate tail text if parent context is translatable and child is not protected
        if not protected_element and child.tail and child.tail.strip():
            child.tail = translate_text_value(child.tail, engine, protector)


def run_translation(config: RuntimeConfig) -> Path:
    parsed = parse_xml_file(config.input_path)

    classifier_config = ClassifierConfig(
        translate_comments=config.translate_comments,
        translate_cdata=False,
    )

    terminology = TerminologyMemory(
        preferred_terms={
            "lógica computacional": "computational logic",
            "inteligencia artificial": "artificial intelligence",
            "inteligencia artificial simbólica": "symbolic artificial intelligence",
            "tabla de verdad": "truth table",
            "teorema": "theorem",
            "demostración": "proof",
            "algoritmo": "algorithm",
            "grafo": "graph",
        }
    )

    backend = PassthroughTranslatorBackend()
    engine = XMLTranslationEngine(backend=backend, terminology=terminology)
    protector = TextProtector()

    process_element(parsed.root, engine, protector, classifier_config)

    parsed.tree.write(config.output_path, encoding="utf-8", xml_declaration=True)

    xml_text = config.output_path.read_text(encoding="utf-8")
    validation = combine_results(
        validate_well_formed_xml(xml_text),
        ensure_no_placeholders_remain(xml_text),
    )

    if not validation.valid:
        raise RuntimeError("Validation failed:\n- " + "\n- ".join(validation.errors))

    return config.output_path


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Translate XML safely without breaking structure.")
    parser.add_argument("input", help="Path to input XML")
    parser.add_argument(
        "-o",
        "--output",
        help="Path to output XML. Defaults to <input>.translated.xml",
        default=None,
    )
    parser.add_argument(
        "--translate-comments",
        action="store_true",
        help="Translate XML comments if implemented in the backend.",
    )
    return parser


def main() -> None:
    args = build_arg_parser().parse_args()
    input_path = Path(args.input)
    output_path = Path(args.output) if args.output else input_path.with_suffix(".translated.xml")

    config = RuntimeConfig(
        input_path=input_path,
        output_path=output_path,
        translate_comments=args.translate_comments,
    )

    result = run_translation(config)
    print(str(result))


if __name__ == "__main__":
    main()