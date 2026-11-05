#!/usr/bin/env python3
"""Gera Olivia_Kalicinski_CV_ATS.pdf: a versao que a maquina le bem.

Mesmo conteudo do CV bonito (vem de conteudo.py), em coluna unica, sem foto,
com os cabecalhos que um leitor automatico procura: Summary, Experience,
Skills, Education.

    python3 gerar-cv-ats.py

Use esta no formulario com campo de upload. A outra, quando o arquivo vai
direto para uma pessoa.
"""

from pathlib import Path

from reportlab.lib.colors import Color
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas

import conteudo as C

AQUI = Path(__file__).parent
SAIDA = AQUI / "Olivia_Kalicinski_CV_ATS.pdf"

LARGURA, ALTURA = A4
MARGEM = 56
COLUNA = LARGURA - MARGEM * 2
TINTA = Color(0.1, 0.1, 0.1)
RODAPE = 56          # distancia do fim da pagina em que o texto para


class Pagina:
    """Escreve de cima para baixo e vira a pagina sozinha."""

    def __init__(self, c):
        self.c = c
        self.y = ALTURA - MARGEM

    def quebra_se_precisar(self, altura):
        if self.y - altura < RODAPE:
            self.c.showPage()
            self.y = ALTURA - MARGEM

    def linha(self, texto, *, fonte="Helvetica", corpo=10, espaco_antes=0,
              entrelinha=1.35, recuo=0):
        self.y -= espaco_antes
        self.c.setFont(fonte, corpo)
        self.c.setFillColor(TINTA)
        largura = COLUNA - recuo
        palavras, atual = texto.split(), ""
        linhas = []
        for palavra in palavras:
            teste = f"{atual} {palavra}".strip()
            if stringWidth(teste, fonte, corpo) <= largura:
                atual = teste
            else:
                linhas.append(atual)
                atual = palavra
        if atual:
            linhas.append(atual)
        for l in linhas:
            self.quebra_se_precisar(corpo * entrelinha)
            # virar a pagina reseta a fonte do canvas, entao ela volta aqui
            self.c.setFont(fonte, corpo)
            self.c.setFillColor(TINTA)
            self.y -= corpo * entrelinha
            self.c.drawString(MARGEM + recuo, self.y, l)

    def secao(self, titulo):
        self.quebra_se_precisar(42)
        self.y -= 20
        self.c.setFont("Helvetica-Bold", 11.5)
        self.c.setFillColor(TINTA)
        self.y -= 11.5
        self.c.drawString(MARGEM, self.y, titulo.upper())
        self.y -= 5
        self.c.setLineWidth(0.6)
        self.c.line(MARGEM, self.y, LARGURA - MARGEM, self.y)
        self.y -= 4

    def bullet(self, texto):
        self.c.setFont("Helvetica", 10)
        self.quebra_se_precisar(14)
        self.c.drawString(MARGEM, self.y - 13.5, "•")
        self.linha(texto, recuo=12)


def main():
    c = canvas.Canvas(str(SAIDA), pagesize=A4)
    c.setTitle(f"{C.NOME} | Growth, Creative & CRO")
    c.setAuthor(C.NOME)
    c.setSubject("Curriculum vitae")

    p = Pagina(c)

    # cabecalho: nome, cargo pretendido e como falar com ela
    p.linha(C.NOME, fonte="Helvetica-Bold", corpo=19)
    p.linha("Growth / Marketing Lead", fonte="Helvetica", corpo=11,
            espaco_antes=2)
    contato = [C.EMAIL, C.LINKEDIN, C.SITE, C.LOCAL]
    if C.TELEFONE:
        contato.insert(1, C.TELEFONE)
    p.linha(" · ".join(contato), corpo=9.5, espaco_antes=4)

    p.secao("Summary")
    for paragrafo in C.PERFIL:
        p.linha(paragrafo, espaco_antes=6)
    p.linha(C.ARRANJO, espaco_antes=6)

    p.secao("Experience")
    p.linha(f"{C.CARGO}, {C.EMPRESA}", fonte="Helvetica-Bold", corpo=10.5,
            espaco_antes=8)
    p.linha(C.PERIODO, corpo=9.5)
    p.linha(C.RESUMO_CARGO, espaco_antes=4)
    for texto in C.RESULTADOS:
        p.bullet(texto)

    for titulo, onde, quando, texto in C.EXPERIENCIAS:
        p.linha(f"{titulo}, {onde}", fonte="Helvetica-Bold", corpo=10.5,
                espaco_antes=12)
        p.linha(quando, corpo=9.5)
        p.linha(texto, espaco_antes=4)

    p.secao("Skills")
    for titulo, itens in C.CAPACIDADES:
        p.linha(f"{titulo}: " + ", ".join(itens), espaco_antes=6)

    p.secao("Languages")
    p.linha(", ".join(f"{i} ({n})" for i, n in C.IDIOMAS), espaco_antes=6)

    p.secao("Education")
    for titulo, texto in C.FORMACAO:
        p.linha(titulo, fonte="Helvetica-Bold", corpo=10.5, espaco_antes=8)
        p.linha(texto)

    c.save()
    print(f"{SAIDA}  ({SAIDA.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
