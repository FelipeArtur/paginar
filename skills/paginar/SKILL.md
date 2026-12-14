---
name: paginar
description: Export local HTML files and Jupyter notebooks (.ipynb) to PDF with Chromium. Use for print CSS, saved notebook results, code-free reports or batch conversion. Converte HTML e notebooks em PDF, inclusive em lote.
license: MIT
---

# Paginar

Run the bundled script on Linux with Python 3.9+ and venv. Set `skill_dir` to the absolute directory containing this SKILL.md. Keep the working directory where the user's inputs are located. First use may download Playwright, Chromium and nbconvert.

```sh
python3 "$skill_dir/scripts/paginar" "document.html"
python3 "$skill_dir/scripts/paginar" --portrait --hide-code "report.ipynb"
```

- Use trusted files. Chromium can run JavaScript and fetch external resources.
- HTML follows the document's print CSS. For notebooks, use saved outputs without running cells. Default paper is A4 landscape. The two flags above only affect notebooks.
- Pass multiple paths in one call. Directories include only top-level notebooks. Name inputs distinctly if they would produce the same PDF.
- Each successful export replaces the PDF beside its source. If the user needs the old version, preserve it before running.
- Check the printed paths. Exit code 1 can mean partial success. Report failed files separately. If Chromium is missing, use the install command in the error message.
- For layout reviews, check page count with `pdfinfo` and inspect pages rendered with `pdftoppm` for clipped tables, images and page breaks. Say what you verified and link the PDFs in the user's language.
