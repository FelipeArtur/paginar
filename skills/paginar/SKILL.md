---
name: paginar
description: Converta HTML e notebooks Jupyter em PDF com Chromium, individualmente ou em lote. Use para imprimir HTML com o CSS original ou exportar resultados salvos de notebooks. Não edita PDFs existentes.
license: MIT
---

# Paginar

Use a pasta deste arquivo como `skill_dir`. O script requer Linux e Python 3.9+ com venv. A primeira execução pode baixar pacotes e Chromium.

```sh
python3 "$skill_dir/scripts/paginar" "/caminho/documento.html"
python3 "$skill_dir/scripts/paginar" --retrato --sem-codigo "/caminho/análise.ipynb"
```

- Agrupe arquivos na mesma chamada. Pastas incluem apenas notebooks do primeiro nível.
- HTML usa o CSS de impressão da fonte. O Chromium pode executar JavaScript e carregar recursos externos.
- Notebooks usam A4 paisagem. `--retrato` muda a orientação e `--sem-codigo` oculta as entradas. Só execute células com autorização explícita.
- Cada PDF substitui o anterior ao lado da entrada após impressão bem-sucedida. Se precisar preservar versões ou evitar conflitos, use nomes distintos e mantenha os caminhos dos recursos relativos.

Código 1 admite sucesso parcial. Confira os caminhos impressos e informe falhas por arquivo. Se faltar o navegador, siga o comando indicado pelo Paginar.

Para revisar a paginação, use `pdfinfo` e examine as páginas renderizadas com `pdftoppm`. Confira tabelas, imagens, margens e quebras. Entregue os PDFs e diga o que conseguiu verificar.
