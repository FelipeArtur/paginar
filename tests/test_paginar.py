"""Run standard checks or use --integration to generate PDFs with Chromium.

    python tests/test_paginar.py
    python tests/test_paginar.py --integration
"""
import importlib.machinery
import importlib.util
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

raiz = pathlib.Path(__file__).resolve().parents[1]
skill = raiz / 'skills/paginar'
script = skill / 'scripts/paginar'
carregador = importlib.machinery.SourceFileLoader('paginar', str(script))
spec = importlib.util.spec_from_loader('paginar', carregador)
paginar = importlib.util.module_from_spec(spec)
carregador.exec_module(paginar)

with tempfile.TemporaryDirectory(prefix='paginar-testes-') as tmp:
    pasta = pathlib.Path(tmp)
    instalada = shutil.copytree(skill, pasta / 'agente/skills/paginar', symlinks=True)
    conversor = instalada / 'scripts/paginar'
    assert instalada in conversor.resolve().parents
    subprocess.run([sys.executable, str(conversor), '--help'], cwd=pasta,
                   check=True, capture_output=True)
    nb = pasta / 'meu-caderno.ipynb'
    for source, esperado in [(['# Vendas 2025\n', 'texto'], 'Vendas 2025'),
                             ('# Vendas 2025\ntexto', 'Vendas 2025'),
                             ('## Subtítulo', 'meu caderno')]:
        nb.write_text(json.dumps({'cells': [{'cell_type': 'markdown', 'source': source}]}))
        assert paginar.titulo_do_notebook(nb) == esperado

    doc = pasta / 'documento.HTML'
    doc.write_text('<!doctype html><meta charset="utf-8"><h1>Documento de teste</h1>')
    invalido = pasta / 'dados.txt'
    invalido.write_text('texto')
    alvos, erros = paginar.arquivos([str(doc), str(doc), str(nb),
                                    str(invalido), str(pasta / 'ausente.html')])
    assert alvos == [doc, nb] and len(erros) == 2
    nb.with_suffix('.html').write_text('mesmo destino')
    alvos, erros = paginar.arquivos([str(nb), str(nb.with_suffix('.html'))])
    assert alvos == [nb] and len(erros) == 1
    assert paginar.arquivos([str(pasta)])[0] == [nb]

    class PaginaComFalha:
        fechada = False

        def goto(self, *args, **kwargs):
            pass

        def pdf(self, path, **kwargs):
            pathlib.Path(path).write_bytes(b'PDF incompleto')
            raise OSError('falha de impressão simulada')

        def close(self):
            self.fechada = True

    class Navegador:
        def new_page(self):
            return pagina

    pdf = doc.with_suffix('.pdf')
    pdf.write_bytes(b'PDF anterior')
    class Exportador:
        def from_filename(self, nome):
            return '<head></head>', {}

    nb.write_text('{"cells": []}')
    for entrada in (doc, nb):
        pagina = PaginaComFalha()
        try:
            paginar.gerar(entrada, 'landscape', Navegador(), Exportador())
            raise AssertionError('a falha de impressão deveria propagar')
        except OSError:
            pass
        assert pagina.fechada and not list(pasta.glob('.paginar-*'))
    assert pdf.read_bytes() == b'PDF anterior'
    assert not nb.with_suffix('.pdf').exists()

    if '--integration' in sys.argv:
        shutil.copyfile(raiz / 'examples/document.html', doc)
        exemplo = pasta / 'relatorio.ipynb'
        shutil.copyfile(raiz / 'examples/report.ipynb', exemplo)
        quebrado = pasta / 'quebrado.ipynb'
        quebrado.write_text('{')
        quebrado.with_suffix('.pdf').write_bytes(b'PDF preservado')
        resultado = subprocess.run([sys.executable, str(conversor), str(quebrado),
                                     str(doc), str(exemplo), '--hide-code', '--portrait'],
                                    cwd=pasta, capture_output=True, text=True)
        assert resultado.returncode == 1, resultado.stderr
        assert 'Failed to convert' in resultado.stderr
        for entrada in (doc, exemplo):
            assert entrada.with_suffix('.pdf').read_bytes().startswith(b'%PDF-')
        if shutil.which('pdfinfo'):
            info = subprocess.check_output(['pdfinfo', exemplo.with_suffix('.pdf')], text=True)
            size = next(line for line in info.splitlines() if line.startswith('Page size:'))
            width, _, height = size.split(':', 1)[1].split()[:3]
            assert float(width) < float(height), size
        if shutil.which('pdftotext'):
            texto = subprocess.run(['pdftotext', str(exemplo.with_suffix('.pdf')), '-'],
                                   check=True, capture_output=True, text=True).stdout
            assert 'import numpy as np' not in texto
            assert 'Out[1]:' not in texto and 'In [1]:' not in texto
            assert '2025-01' in texto, 'os resultados salvos devem aparecer no PDF'
        assert quebrado.with_suffix('.pdf').read_bytes() == b'PDF preservado'
        assert not list(pasta.glob('.paginar-*'))
        print('Integration passed. Converted HTML and notebook, isolated failure and cleaned up temporary files.')

print('ok')
