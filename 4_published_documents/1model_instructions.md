# AI Agent Instructions - Published Documents

> This file provides context for AI agents managing published documents in the Second Brain knowledge management system.

---

## Folder Purpose

**Published Documents** contains finalized content ready for external sharing:
- Final reports and deliverables
- Exported content for websites or platforms
- Shared documents with collaborators
- Archived versions of published work

---

## Publishing Workflow

### Step 1: Prepare Content
1. Finalize document in `user_created_documents/`
2. Complete all citations and references
3. Proofread and quality check
4. Get approval if required

### Step 2: Export/Convert
```
user_created_documents/draft_report.md
    ↓ (finalize)
published_documents/Final_Report_2024-12.md
```

### Step 3: Distribute
- Copy to sharing platforms
- Export to required formats (PDF, HTML, DOCX)
- Update any live deployments

---

## File Naming Convention

Published documents use formal naming:
```
[Type]_[Title]_[Date].[ext]

Examples:
Report_Q4_Market_Analysis_2024-12.md
Brief_Executive_Summary_2024-12-15.md
Presentation_Strategy_Overview_2024-12.md
```

---

## Quality Checklist

Before publishing, verify:

- [ ] All content is accurate and current
- [ ] Sources are properly cited
- [ ] No sensitive/confidential information exposed
- [ ] Formatting is clean and consistent
- [ ] Date stamps are updated
- [ ] Links work correctly
- [ ] Document has been reviewed/approved

---

## Document Types

| Type | Purpose | Audience |
|------|---------|----------|
| **Report** | Detailed analysis and findings | Stakeholders |
| **Brief** | Executive summary, key points | Decision makers |
| **Guide** | How-to instructions | Team members |
| **Presentation** | Visual summary for meetings | Various |
| **Archive** | Historical record | Future reference |

---

## Version Control

Published documents are snapshots in time:
- Never edit a published document directly
- Create new versions with updated dates
- Keep an archive of previous versions

```
published_documents/
├── Report_Market_Analysis_2024-12.md    # Current
├── archive/
│   ├── Report_Market_Analysis_2024-09.md
│   └── Report_Market_Analysis_2024-06.md
```

---

## For AI Agents

When managing published documents:
- **Preserve integrity** - Don't modify published versions
- **Track distribution** - Note where documents were shared
- **Maintain archives** - Keep historical versions accessible
- **Update indexes** - Ensure published content is discoverable

### Publishing standards:
- Final documents should stand alone
- Include all necessary context
- Remove internal notes and drafts markers
- Ensure consistent branding/formatting

---

## Export Formats

Common export targets:

### Web/HTML
```bash
# Markdown to HTML
pandoc document.md -o document.html
```

### PDF
```bash
# Markdown to PDF
pandoc document.md -o document.pdf
```

### Document ZIP
```bash
# Package multiple files
zip -r published_package.zip *.md
```

---

## Deployment (Optional)

For web publishing:
```bash
# Example: Deploy to Vercel
cd publish_directory
vercel --prod
```

For shared drives:
- Copy to designated sharing location
- Set appropriate permissions
- Notify recipients

---

*These instructions help AI agents understand the purpose and workflow for published document management.*
