from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional
import xml.etree.ElementTree as ET


@dataclass
class ParsedXML:
    tree: ET.ElementTree
    root: ET.Element
    source_path: Path
    xml_declaration: bool = True
    encoding: str = "utf-8"


class XMLParserError(Exception):
    pass


def parse_xml_file(path: str | Path) -> ParsedXML:
    source_path = Path(path)
    if not source_path.exists():
        raise XMLParserError(f"XML file not found: {source_path}")

    try:
        parser = ET.XMLParser()
        tree = ET.parse(source_path, parser=parser)
        root = tree.getroot()
        return ParsedXML(
            tree=tree,
            root=root,
            source_path=source_path,
            xml_declaration=True,
            encoding="utf-8",
        )
    except ET.ParseError as exc:
        raise XMLParserError(f"Malformed XML: {exc}") from exc


def xml_to_string(tree: ET.ElementTree, encoding: str = "utf-8") -> bytes:
    return ET.tostring(tree.getroot(), encoding=encoding)