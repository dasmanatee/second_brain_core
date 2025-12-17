# AI Agent Instructions - Ingested Documents

> This file provides context for AI agents working with ingested documents in the Second Brain knowledge management system.

---

## Folder Purpose

**Ingested Documents** contains processed, AI-ready versions of source materials:
- Markdown conversions of PDFs and spreadsheets
- Cleaned and structured text extracts
- Transcriptions (audio/video to text)
- Web content saved as markdown

---

## Document Characteristics

Documents in this folder should be:
- **Markdown format** - Universal, AI-readable
- **Searchable** - Plain text for semantic/keyword search
- **Structured** - Headers, lists, tables preserved
- **Referenced** - Links back to source documents where applicable

---

## Ingestion Workflow

### From Source Documents:
```
source_documents/report.pdf
    ↓ (conversion)
ingested_documents/report.md
```

### From Web/External:
```
Web Article → Save as Markdown → ingested_documents/article.md
```

### From Kindle/Books:
```
Book Screenshots → OCR → ingested_documents/book_title.md
```

---

## File Structure Standards

### Headers
```markdown
# Document Title

**Source:** original_filename.pdf
**Date:** YYYY-MM-DD
**Category:** Research | Reference | Data | Media

---

[Document content begins here]
```

### Page References
For converted PDFs, preserve page markers:
```markdown
<!-- Page 1 -->
Content from page 1...

<!-- Page 2 -->
Content from page 2...
```

### Tables
Convert to markdown tables:
```markdown
| Column A | Column B | Column C |
|----------|----------|----------|
| Data 1   | Data 2   | Data 3   |
```

---

## For AI Agents

When working with ingested documents:
- **Search first** - Check if content already exists before re-ingesting
- **Cite sources** - Reference original document and page/section
- **Cross-reference** - Link related documents together
- **Update metadata** - Keep source references current

### Quality checks:
- Verify markdown renders correctly
- Ensure tables and lists are properly formatted
- Check for extraction artifacts or errors
- Confirm all pages/sections are captured

---

## Integration with Vector Search

Ingested documents are indexed for semantic search:
- Each markdown file becomes searchable
- Headers create logical chunks
- Page markers enable precise citations

To re-index after changes:
```bash
# Example with Weaviate
python index_documents.py ingested_documents/
```

---

*These instructions help AI agents understand the purpose and standards for ingested document management.*
