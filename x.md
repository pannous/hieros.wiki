---
name: pdf-extract
description: Extract text from PDF using document-skills
arguments:
  - name: file
    description: Path to PDF file
---

using ~/.claude/plugins/marketplaces/anthropic-agent-skills/document-skills/

Extract text from the PDF file at `$1` using the document-skills pdf skill and save the output to `${1%.pdf}.txt`
