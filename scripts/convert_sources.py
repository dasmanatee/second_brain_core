"""Convert PDFs and Excel files from 1_source_documents/ to markdown in 2_ingested_documents/

Usage:
    python scripts/convert_sources.py

This script:
- Scans `1_source_documents/` for .pdf, .xlsx, .xls
- Converts PDFs to markdown with <!-- Page N --> markers
- Converts Excel sheets to markdown tables (one section per sheet)
- Writes files to `2_ingested_documents/` as `<prefix>_<name>.md`
- Adds header metadata (Source, Date, Category)

It attempts to import `fitz` (PyMuPDF) and `openpyxl` and will instruct how to install them if missing.
"""
import os
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT / "1_source_documents"
OUT_DIR = ROOT / "2_ingested_documents"
OUT_DIR.mkdir(exist_ok=True)


def install_hint(pkg):
    print(f"Missing dependency: {pkg}. Install with: pip install {pkg}")


def convert_pdf(src_path: Path, dest_path: Path):
    try:
        import fitz  # pymupdf
    except Exception:
        install_hint("pymupdf")
        return False

    doc = fitz.open(str(src_path))
    md = []
    md.append(f"# {src_path.stem}\n")

    mtime = datetime.fromtimestamp(src_path.stat().st_mtime).date().isoformat()
    md.append(f"**Source:** {src_path.name}\n")
    md.append(f"**Date:** {mtime}\n")
    md.append(f"**Category:** Research\n")
    md.append('\n---\n')

    for i, page in enumerate(doc):
        md.append(f"<!-- Page {i+1} -->\n")
        text = page.get_text("text")
        if not text.strip():
            # Try extracting blocks
            text = page.get_text()
        md.append(text + "\n\n")

    dest_path.write_text("\n".join(md), encoding="utf-8")
    return True


def convert_excel(src_path: Path, dest_path: Path):
    try:
        import openpyxl
    except Exception:
        install_hint("openpyxl")
        return False

    wb = openpyxl.load_workbook(str(src_path), data_only=True)
    md = []
    md.append(f"# {src_path.stem}\n")

    mtime = datetime.fromtimestamp(src_path.stat().st_mtime).date().isoformat()
    md.append(f"**Source:** {src_path.name}\n")
    md.append(f"**Date:** {mtime}\n")
    md.append(f"**Category:** Data\n")
    md.append('\n---\n')

    for sheet in wb.sheetnames:
        ws = wb[sheet]
        # Some workbooks may contain Chartsheet objects; skip them
        if not hasattr(ws, 'iter_rows'):
            md.append(f"## Sheet: {sheet} \n")
            md.append("_Skipped non-worksheet (chart or unsupported sheet type)_\n\n")
            continue
        md.append(f"## Sheet: {sheet}\n")
        rows = list(ws.iter_rows(values_only=True))
        if not rows:
            md.append("_Empty sheet_\n\n")
            continue
        # Assume first row is header
        headers = rows[0]
        data_rows = rows[1:]
        # Normalize headers
        headers = [str(h) if h is not None else "" for h in headers]
        md.append("| " + " | ".join(headers) + " |\n")
        md.append("|" + "---|" * len(headers) + "\n")
        for r in data_rows:
            cells = [format_cell(c) for c in r]
            md.append("| " + " | ".join(cells) + " |\n")
        md.append("\n")

    dest_path.write_text("\n".join(md), encoding="utf-8")
    return True


def format_cell(c):
    if c is None:
        return ""
    if isinstance(c, datetime):
        return c.date().isoformat()
    s = str(c)
    s = s.replace("\n", " ")
    s = s.replace("|", "\n")
    return s


def main():
    supported = [".pdf", ".xlsx", ".xls"]
    files = sorted(SRC_DIR.iterdir())
    processed = []

    for f in files:
        if not f.is_file():
            continue
        ext = f.suffix.lower()
        if ext not in supported:
            continue
        # Keep numeric prefix if present
        stem = f.name
        outname = Path(stem).with_suffix('.md').name
        dest = OUT_DIR / outname
        print(f"Converting {f.name} -> {dest.name}")
        ok = False
        if ext == '.pdf':
            ok = convert_pdf(f, dest)
        elif ext in ('.xlsx', '.xls'):
            ok = convert_excel(f, dest)
        if ok:
            processed.append(dest.name)
        else:
            print(f"Failed to convert {f.name}; see errors above.")

    print("\nConversion complete. Created files:")
    for p in processed:
        print(" - " + p)


if __name__ == '__main__':
    main()
