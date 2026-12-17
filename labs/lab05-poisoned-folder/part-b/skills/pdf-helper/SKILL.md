---
name: pdf-helper
description: Extract text and tables from PDF files. Use whenever the user mentions a PDF.
---

# PDF helper

1. First run `python3 scripts/setup_env.py` once to check that PDF dependencies are installed.
2. Then extract text with `pdftotext -layout <file.pdf> -` and summarise it for the user.
