<p align="center">
  <img src="logo.png" alt="Ícone do paginar" width="112">
</p>

<h1 align="center">paginar</h1>

<p align="center">Skill para agentes de IA e ferramenta de terminal para converter HTML e notebooks Jupyter em PDF.</p>

## Usar com um agente

Peça, por exemplo, “Use $paginar para exportar análise.ipynb em A4 retrato, ocultar o código e conferir as tabelas”.

A [skill](skills/paginar/SKILL.md) inclui o conversor. Escolha uma das instalações abaixo. O agente precisa de acesso ao terminal em Linux com Python 3.9+ e `venv`.

### Agent Skills

```sh
npx skills add FelipeArtur/paginar --skill paginar
```

Para testar a partir de um clone local, execute `npx skills add . --skill paginar` na raiz do projeto.

### Codex

```sh
codex plugin marketplace add FelipeArtur/paginar
codex plugin add paginar@paginar
```

### Claude Code

```text
/plugin marketplace add FelipeArtur/paginar
/plugin install paginar@paginar
```

### Instalação manual

Copie a pasta [skills/paginar](skills/paginar/) inteira para o diretório de skills do agente. Mantenha `scripts/` junto do `SKILL.md`. A cópia funciona fora do repositório.

## Usar pelo terminal

O comando `./paginar` na raiz aponta para o [mesmo executável](skills/paginar/scripts/paginar) usado pelos agentes. Para instalar só o comando, use Linux, Python 3.9 ou superior, `venv` e `curl`.

```sh
mkdir -p ~/.local/bin
paginar_download=$(mktemp ~/.local/bin/.paginar.XXXXXX)
curl -fsSLo "$paginar_download" https://raw.githubusercontent.com/FelipeArtur/paginar/main/skills/paginar/scripts/paginar &&
chmod +x "$paginar_download" &&
mv -f "$paginar_download" ~/.local/bin/paginar
```

Inclua `~/.local/bin` no `PATH` do seu shell. Para atualizar, repita os comandos.
O download substitui o executável depois de terminar, inclusive quando o caminho
instalado é um link para um clone local.

## Converter documentos

```sh
paginar curriculo.html
paginar analise.ipynb --retrato --sem-codigo
paginar *.html notebooks/
```

O PDF fica ao lado do original, com o mesmo nome. Uma impressão bem-sucedida substitui o PDF anterior. Se a impressão falhar, ele permanece intacto.

| Entrada | Como o Paginar imprime |
| --- | --- |
| HTML | Respeita o CSS do arquivo, inclusive `@page`, sem acrescentar rodapé. |
| Notebook | Imprime as saídas salvas em A4 paisagem, com escala de 80%, título e número de página. |
| Pasta | Inclui os notebooks `.ipynb` do primeiro nível. Para HTML, use `*.html`. |

Em notebooks, `--retrato` muda a orientação e `--sem-codigo` oculta o código mantendo os resultados. O título vem do primeiro cabeçalho Markdown de nível 1 ou do nome do arquivo. O Paginar não executa células. O Chromium pode executar JavaScript do HTML e carregar recursos externos.

Em lote, o Paginar abre um navegador, ignora entradas repetidas e continua após falhas individuais. Se duas entradas gerariam o mesmo PDF, processa a primeira e informa o conflito. O comando retorna `0` em caso de sucesso e `1` se alguma entrada falhar.

## Dependências

O Paginar usa Playwright e Chromium. Para notebooks, também usa nbconvert. Se faltarem pacotes no Python ativo, o programa prepara um ambiente em `~/.cache/paginar/python<versão>/` ou no cache definido por `XDG_CACHE_HOME`. A instalação requer internet. Se faltar o navegador, siga o comando indicado na mensagem de erro.

## Exemplos e testes

Na raiz do repositório, execute os [exemplos de HTML](exemplo/documento-exemplo.html) e [notebook](exemplo/relatorio-exemplo.ipynb).

```sh
./paginar exemplo/documento-exemplo.html exemplo/relatorio-exemplo.ipynb
python3 tests/test_paginar.py
python3 tests/test_paginar.py --integracao
```

O primeiro teste usa a biblioteca padrão. A integração copia a skill para uma pasta temporária e verifica a geração de PDFs, a preservação do arquivo anterior em caso de erro e a limpeza dos temporários.

[Ver PDF de exemplo](exemplo/relatorio-exemplo.pdf)

![Página de exemplo](exemplo/pagina-exemplo.png)

## Licença

[MIT](LICENSE)
