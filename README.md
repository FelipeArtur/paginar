<p align="center">
  <img src="logo.png" alt="Ícone do paginar" width="112">
</p>

<h1 align="center">paginar</h1>

<p align="center">Skill para agentes de IA e ferramenta de terminal para converter HTML e notebooks Jupyter em PDF.</p>

## Usar com um agente

Peça, por exemplo, “Use $paginar para exportar análise.ipynb em A4 retrato, ocultar o código e conferir as tabelas”.

Escolha uma forma de instalação. A [skill](skills/paginar/SKILL.md) inclui o conversor. O agente precisa de acesso ao terminal em Linux e Python 3.9 ou superior com `venv`.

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

Se faltarem pacotes, o script instala as dependências em um ambiente Python
isolado e baixa o Chromium headless. Esse preparo exige internet. As próximas
execuções reutilizam o ambiente e o navegador baixado. O Python do sistema
continua com seus próprios pacotes.

## Converter documentos

```sh
paginar curriculo.html
paginar relatorio.ipynb
paginar documento.html outro.html analise.ipynb
paginar *.html
paginar notebooks/
```

Cada PDF fica ao lado da entrada, com o mesmo nome e extensão `.pdf`.
Uma pasta seleciona somente os notebooks `.ipynb` diretamente dentro dela.
Para HTML, informe os arquivos ou use um glob como `*.html`.

O lote compartilha um navegador. Notebooks também compartilham um conversor
nbconvert, carregado uma vez. Se um arquivo falhar, o comando informa o
problema e continua com os demais. O código de saída é `1` quando alguma entrada
ou conversão falha e `0` quando todas terminam. Entradas repetidas são processadas
uma vez; documentos que gerariam o mesmo PDF são sinalizados como conflito.

Uma nova conversão substitui o PDF existente depois que a impressão termina.
Se ela falhar, o PDF anterior permanece.

## HTML e notebooks

| Entrada | Tratamento |
| --- | --- |
| `.html` | Imprime o documento com seu CSS, tamanho de página e margens. |
| `.ipynb` | Converte as saídas salvas para HTML e aplica paginação A4. |

HTML mantém o layout do autor, com escala 1 e sem rodapé adicional. Você pode
usar `@page` no CSS para definir papel e margens. Isso serve, por exemplo, para
imprimir um currículo que já tem seu próprio template.

Notebooks usam A4 paisagem, escala 0,8 e rodapé com título e número da página.
O título vem do primeiro cabeçalho Markdown `#`, ou do nome do arquivo quando
o cabeçalho falta. O CSS tenta manter figuras e saídas na mesma página;
conteúdo maior que uma página ainda pode precisar de ajustes no documento.

```sh
paginar relatorio.ipynb --retrato
paginar relatorio.ipynb --sem-codigo
paginar --help
```

`--retrato` muda o papel do notebook para A4 retrato. `--sem-codigo` oculta as
células de código e mantém os resultados. As duas opções se aplicam a notebooks.

O `paginar` imprime as saídas salvas e não executa células. Se quiser executar o notebook e salvar novas saídas, use o comando abaixo apenas com código de confiança.

```sh
jupyter nbconvert --to notebook --execute --inplace relatorio.ipynb
```

## Dependências

HTML usa Playwright. Notebooks também usam nbconvert. Se o Python ativo já tem
os pacotes necessários, o script usa esse ambiente. Caso contrário, usa
`~/.cache/paginar/python<versão>/`. A variável `XDG_CACHE_HOME`, quando definida,
altera a raiz desse cache.

O Chromium usa o cache padrão do Playwright, normalmente
`~/.cache/ms-playwright`. Se os pacotes já estão instalados mas o navegador
falta, a mensagem de erro mostra o comando para baixá-lo.

Temporários de conversão são removidos ao terminar. O ambiente Python e o
navegador ficam disponíveis para outras execuções.

## Usar um clone local

O executável funciona direto do repositório:

```sh
git clone git@github.com:FelipeArtur/paginar.git
cd paginar
./paginar exemplo/documento-exemplo.html
./paginar exemplo/relatorio-exemplo.ipynb
```

O primeiro comando de conversão produz um PDF A4 em retrato. O segundo produz
um relatório A4 em paisagem com as saídas salvas do notebook.

## Exemplo e verificação

O [documento HTML](exemplo/documento-exemplo.html) tem texto e uma tabela, com
papel e margens definidos em CSS.

O [notebook de exemplo](exemplo/relatorio-exemplo.ipynb) contém dados sintéticos,
uma tabela e dois gráficos. Veja o [PDF](exemplo/relatorio-exemplo.pdf):

![Página de exemplo](exemplo/pagina-exemplo.png)

```sh
python tests/test_paginar.py
python tests/test_paginar.py --integracao
```

A primeira checagem usa somente a biblioteca padrão. A integração exige
Playwright, nbconvert e Chromium no ambiente de teste e verifica PDFs reais,
continuidade após falha e limpeza dos temporários.

## Estrutura

- `skills/paginar/` contém as instruções, os metadados da interface e o conversor.
- `.agents/plugins/` e `.codex-plugin/` registram o plugin no Codex.
- `.claude-plugin/` registra o mesmo pacote no Claude Code.
- `exemplo/` reúne entradas e resultados de referência.
- `tests/` verifica a CLI e a execução da skill em uma pasta isolada.

## Licença

MIT.
