---
name: paginar
description: Converta arquivos HTML (.html) e notebooks Jupyter (.ipynb) em PDF com Chromium, individualmente ou em lote. Use para imprimir documentos HTML com o CSS original ou exportar os resultados salvos de notebooks. Para editar, juntar ou extrair dados de PDFs existentes, use outra ferramenta.
license: MIT
---

# Paginar

Resolva `scripts/paginar` a partir da pasta deste SKILL.md. Defina `skill_dir` como o caminho absoluto dessa pasta e use caminhos absolutos para as entradas. A execução requer Linux e Python 3.9+ com venv. O primeiro uso pode baixar dependências e Chromium.

```sh
python3 "$skill_dir/scripts/paginar" "/caminho/documento.html"
python3 "$skill_dir/scripts/paginar" --retrato --sem-codigo "/caminho/análise.ipynb"
```

- Passe vários arquivos na mesma chamada. Uma pasta inclui apenas os notebooks diretamente dentro dela. Liste arquivos HTML explicitamente.
- HTML usa o CSS de impressão do documento. Ajuste `@page` na fonte se o usuário pedir outro formato. Chromium pode executar JavaScript e carregar recursos externos.
- Notebooks usam A4 paisagem. Use `--retrato` para A4 vertical e `--sem-codigo` para ocultar entradas. O conversor lê resultados salvos. Se faltarem resultados, informe a lacuna. Só execute células com autorização explícita.
- O PDF substitui o arquivo de mesmo nome ao lado da entrada após impressão bem-sucedida. Se precisar preservar uma versão ou evitar dois destinos iguais, prepare entradas com nomes distintos e mantenha os caminhos dos recursos relativos.

Confira os arquivos informados na saída. Código 1 pode indicar sucesso parcial. Identifique as falhas por entrada e diferencie PDFs recém-gerados de versões antigas. Se o Chromium faltar, siga o comando de instalação indicado pelo programa.

Para revisar paginação, confira o formato e a contagem com `pdfinfo`, renderize as páginas com `pdftoppm` e examine tabelas, imagens, margens e quebras. Informe o que conseguiu verificar e entregue os caminhos dos PDFs.
