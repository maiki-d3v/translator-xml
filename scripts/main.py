from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import argparse
import xml.etree.ElementTree as ET

from cache import TranslationCache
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
    fast_mode: bool = True
    cache_path: Path | None = None
    skip_validation: bool = False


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

    if not protected_element and translatable_element and element.text and element.text.strip():
        element.text = translate_text_value(element.text, engine, protector)

    for attr_name, attr_value in list(element.attrib.items()):
        if is_translatable_attribute(attr_name, attr_value, classifier_config):
            element.attrib[attr_name] = translate_text_value(attr_value, engine, protector)

    for child in list(element):
        process_element(child, engine, protector, classifier_config)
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

    cache = TranslationCache.load(config.cache_path) if config.cache_path else None
    backend = PassthroughTranslatorBackend()
    engine = XMLTranslationEngine(backend=backend, terminology=terminology, cache=cache)
    protector = TextProtector()

    process_element(parsed.root, engine, protector, classifier_config)

    parsed.tree.write(config.output_path, encoding="utf-8", xml_declaration=True)

    if cache:
        cache.save()

    if not config.skip_validation:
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
    parser.add_argument(
        "--full-review",
        action="store_true",
        help="Disable fast mode and keep stricter validation behaviour.",
    )
    parser.add_argument(
        "--cache",
        help="Path to a translation cache JSON file for resumable fast runs.",
        default=None,
    )
    parser.add_argument(
        "--skip-validation",
        action="store_true",
        help="Skip final validation for the fastest possible run.",
    )
    return parser


def main() -> None:
    args = build_arg_parser().parse_args()
    input_path = Path(args.input)
    output_path = Path(args.output) if args.output else input_path.with_suffix(".translated.xml")
    cache_path = Path(args.cache) if args.cache else input_path.with_suffix(".cache.json")

    config = RuntimeConfig(
        input_path=input_path,
        output_path=output_path,
        translate_comments=args.translate_comments,
        fast_mode=not args.full_review,
        cache_path=cache_path,
        skip_validation=args.skip_validation,
    )

    result = run_translation(config)
    print(str(result))


if __name__ == "__main__":
    main()
