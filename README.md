<p align="center"><img src="logo.png" alt="" width="100"></p>

# Paginar

Export local HTML files and Jupyter notebooks to PDF from an AI agent. Paginar uses Chromium to print HTML with its own CSS and notebooks with their saved results.

**Em português** · Peça ao agente “Use Paginar para converter relatório.ipynb em PDF A4 retrato, sem mostrar o código. Confira se as tabelas cabem na página.”

[Sample PDF](examples/report.pdf) · [Notebook](examples/report.ipynb) · [HTML](examples/document.html) · [Skill instructions](skills/paginar/SKILL.md)

## Install

Your agent needs terminal access on Linux with Python 3.9+ and `venv`. Choose one installation method. The converter ships with the skill.

**Agent Skills** · From your target project, point the installer to a local clone and select your agents.

```sh
npx skills add /path/to/paginar --skill paginar
```

To install from GitHub once the skill is on the default branch, run `npx skills add FelipeArtur/paginar --skill paginar`.

**Manual install** · Copy the entire [skills/paginar](skills/paginar/) directory into your agent's skills directory.

<details>
<summary>Claude Code and Codex plugin commands</summary>

In Claude Code, run

```text
/plugin marketplace add FelipeArtur/paginar
/plugin install paginar@paginar
```

In a terminal with Codex installed, run

```sh
codex plugin marketplace add FelipeArtur/paginar
codex plugin add paginar@paginar
```
</details>

## Export a document

> Use Paginar to export report.ipynb as a portrait PDF. Hide the code, keep the charts and check the page breaks.

| Input | PDF output |
| --- | --- |
| HTML | Uses print CSS, including `@page`, without adding a footer. |
| Jupyter notebook | Prints saved results on A4 landscape at 80% scale, with title and page number. Cells never run. |
| Directory | Converts top-level `.ipynb` files. Pass HTML files explicitly. |

For notebooks, `--portrait` (`--retrato`) changes the orientation. `--hide-code` (`--sem-codigo`) keeps outputs and hides code inputs.

Each PDF goes beside its source. A successful export replaces the previous PDF. A failed print leaves it intact. In a batch, check the reported paths even if the process exits with code 1.

**Use trusted inputs.** Chromium can run JavaScript and load remote content. First use may require internet access to install Playwright, Chromium and nbconvert. Paginar reuses a Python environment under `$XDG_CACHE_HOME/paginar` or `~/.cache/paginar` when packages are missing.

## Try it locally

From the repository root, generate a PDF from the HTML example.

```sh
python3 skills/paginar/scripts/paginar examples/document.html
```

Run the standard-library checks, then test the installed skill with Chromium. Install Poppler utilities for page orientation and text checks.

```sh
python3 tests/test_paginar.py
python3 tests/test_paginar.py --integracao
```

![First page of the sample report](examples/report-preview.png)

[MIT license](LICENSE)
