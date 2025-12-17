# AI Agent Instructions - Source Documents

> This file provides context for AI agents working with source documents in the Second Brain knowledge management system.

---

## Folder Purpose

**Source Documents** contains raw, original materials that serve as the foundation of your knowledge base:
- PDF documents (academic papers, reports, ebooks)
- Excel/CSV data files (financial data, research datasets)
- Original articles or downloaded content
- Course materials and reference documents

---

## Data Pipeline Capabilities

### PDF/Excel to Markdown Conversion

Convert source documents to markdown for AI-friendly consumption:

```bash
python convert_pdf_to_md.py <file_path> [output_path]
```

**Supported formats**:
- `.pdf` → Markdown with `<!-- Page N -->` comments
- `.xlsx`, `.xls` → Markdown tables with sheet headers

**Dependencies**: `pymupdf`, `openpyxl`

---

## Working with Source Documents

### When adding new documents:
1. Place source file in this directory
2. Run conversion script to create markdown version
3. Move converted markdown to `ingested_documents/`

### Naming convention:
- Prefix with numbers for sort order (e.g., `01_document_name.pdf`)
- Use underscores for spaces
- Keep names descriptive but concise
- Include dates when relevant (e.g., `2024-12_quarterly_report.pdf`)

### For AI agents processing documents:
- Always convert to markdown before deep analysis
- Preserve page references for citation
- Extract structured data (tables, lists) into clean formats
- Note document metadata (author, date, source URL if available)

---

## Document Categories

Organize source documents by type:

| Category | Description |
|----------|-------------|
| **Reference** | Foundational materials, guidelines, standards |
| **Research** | Academic papers, market research, studies |
| **Data** | Spreadsheets, datasets, financial records |
| **Media** | Articles, reports, presentations |

---

## Quality Guidelines

When processing source documents:
- Verify document authenticity and source
- Note any extraction errors or OCR issues
- Flag incomplete or corrupted files
- Maintain original files even after conversion

---

*These instructions help AI agents understand the purpose and workflow for source document management.*
