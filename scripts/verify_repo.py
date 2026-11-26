#!/usr/bin/env python3
"""Verificador SDD de integridad documental, SVG, JSON y arquitectura del MVP TRIO MEDICAL SOFT."""

import json
import pathlib
import re
import sys
import xml.etree.ElementTree as ET


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent

    required_files = [
        "README.md",
        "docs/TRIO_MEDICAL_SOFT.md",
        "docs/assets/banner.svg",
        "docs/workflows/ci.yml",
        "CONTRIBUTING.md",
        "SECURITY.md",
        "LICENSE",
    ]
    for rel in required_files:
        path = root / rel
        if not path.is_file() or path.stat().st_size == 0:
            print(f"ERROR: Archivo requerido ausente o vacío: {rel}", file=sys.stderr)
            return 1
        print(f"OK: {rel} ({path.stat().st_size} bytes)")

    svg_files = sorted(root.rglob("*.svg"))
    if not svg_files:
        print("ERROR: No se encontraron archivos .svg", file=sys.stderr)
        return 1
    for svg in svg_files:
        ET.parse(svg)
        print(f"OK SVG XML válido: {svg.relative_to(root)}")

    for jf in sorted(root.rglob("*.json")):
        if ".git" in jf.parts or ".pane" in jf.parts:
            continue
        with jf.open("r", encoding="utf-8") as fh:
            json.load(fh)
        print(f"OK JSON válido: {jf.relative_to(root)}")

    mvp = root / "trio_medical_soft.html"
    if mvp.is_file():
        content = mvp.read_text(encoding="utf-8")
        required_modules = [
            "CLINICAL_CONFIG",
            "DatasetModule",
            "CartEngine",
            "TreeLayoutEngine",
            "SvgTreeRenderer",
            "AppController",
        ]
        missing = [m for m in required_modules if m not in content]
        if missing:
            print(f"ERROR: Faltan módulos en trio_medical_soft.html: {missing}", file=sys.stderr)
            return 1
        ext_scripts = re.findall(r'<script[^>]+src=["\']https?://', content, flags=re.IGNORECASE)
        if ext_scripts:
            print(f"ERROR: Se detectaron scripts remotos en trio_medical_soft.html: {ext_scripts}", file=sys.stderr)
            return 1
        print("OK: trio_medical_soft.html cumple módulos y política zero-external-scripts")
    else:
        print("AVISO: MVP trio_medical_soft.html pendiente de implementación (check SDD aprobado)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
