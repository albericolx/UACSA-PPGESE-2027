# -*- coding: utf-8 -*-
"""
Gerador do TERMO DE RESPONSABILIDADE DE CANDIDATURA EXCLUSIVA
Universidade Federal Rural de Pernambuco (UFRPE) — PRPG — UACSA — PPGESE
Processo Seletivo: Edital de Seleção PPGESE-UFRPE (2027.1 Extra) — Mestrado
"""

import os
from docx import Document
from docx.shared import Cm, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOCX_PATH = os.path.join(BASE_DIR, "Termo_Responsabilidade_Candidatura_Exclusiva_PPGESE_2027.docx")


def add_p(doc, text, align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, italic=False, size=12, indent=0.0, space_before=0, space_after=6, line_spacing=1.5):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.first_line_indent = Cm(indent)
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = line_spacing
    run = p.add_run(text)
    run.font.name = "Arial"
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    return p


def build_termo():
    doc = Document()

    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(3.0)
        section.left_margin = Cm(3.0)
        section.bottom_margin = Cm(2.0)
        section.right_margin = Cm(2.0)

    # Cabeçalho Institucional UFRPE / PRPG / UACSA / PPGESE
    add_p(doc, "UNIVERSIDADE FEDERAL RURAL DE PERNAMBUCO (UFRPE)", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=12, space_after=2, line_spacing=1.2)
    add_p(doc, "PRÓ-REITORIA DE PÓS-GRADUAÇÃO (PRPG)", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=11, space_after=2, line_spacing=1.2)
    add_p(doc, "UNIDADE ACADÊMICA DO CABO DE SANTO AGOSTINHO (UACSA)", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=11, space_after=2, line_spacing=1.2)
    add_p(doc, "PROGRAMA DE PÓS-GRADUAÇÃO EM ENGENHARIA DE SISTEMAS DE ENERGIA (PPGESE)", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=11, space_after=24, line_spacing=1.2)

    # Título
    add_p(doc, "TERMO DE RESPONSABILIDADE DE CANDIDATURA EXCLUSIVA", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=12, space_after=24, line_spacing=1.5)

    # Corpo da declaração (padrão PRPG/UFRPE)
    add_p(
        doc,
        "Eu, JOSÉ ALBÉRICO ROCHA DA SILVA, inscrito(a) no CPF sob o nº [INSERIR CPF] e portador(a) "
        "do documento de identidade RG nº [INSERIR RG / ÓRGÃO EMISSOR], candidato(a) ao Processo Seletivo "
        "regido pelo Edital de Seleção PPGESE-UFRPE (2027.1 Extra) para ingresso no curso de Mestrado do "
        "Programa de Pós-Graduação em Engenharia de Sistemas de Energia (PPGESE) da Unidade Acadêmica do "
        "Cabo de Santo Agostinho (UACSA), da Universidade Federal Rural de Pernambuco (UFRPE), declaro, "
        "para os devidos fins, que:",
        indent=1.25, space_after=10
    )

    add_p(
        doc,
        "1. Estou me candidatando exclusivamente a este Programa de Pós-Graduação stricto sensu "
        "(PPGESE-UFRPE) no âmbito da Universidade Federal Rural de Pernambuco para o período letivo 2027.1, "
        "não possuindo inscrição simultânea em outro processo seletivo de pós-graduação stricto sensu da "
        "instituição em desacordo com as normas da Pró-Reitoria de Pós-Graduação (PRPG/UFRPE);",
        indent=1.25, space_after=8
    )

    add_p(
        doc,
        "2. Estou ciente e de acordo com o Edital de Seleção, o Manual do Candidato e as normas vigentes "
        "da PRPG/UFRPE, compreendendo que a constatação de inscrição simultânea em mais de um processo "
        "seletivo vedado pela instituição implicará minha eliminação/desclassificação de todos os processos "
        "seletivos aos quais estiver concorrendo;",
        indent=1.25, space_after=8
    )

    add_p(
        doc,
        "3. Assumo integral responsabilidade pela veracidade das informações prestadas neste documento e "
        "no ato da inscrição, sob pena das sanções administrativas, civis e penais cabíveis.",
        indent=1.25, space_after=28
    )

    # Local e Data
    add_p(
        doc,
        "[INSERIR CIDADE – UF], 17 de dezembro de 2026.",
        align=WD_ALIGN_PARAGRAPH.RIGHT, size=12, space_after=48
    )

    # Assinatura
    add_p(
        doc,
        "______________________________________________________",
        align=WD_ALIGN_PARAGRAPH.CENTER, size=12, space_after=2, line_spacing=1.15
    )
    add_p(
        doc,
        "JOSÉ ALBÉRICO ROCHA DA SILVA",
        align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=11, space_after=1, line_spacing=1.15
    )
    add_p(
        doc,
        "CPF: [INSERIR CPF] — Candidato(a)",
        align=WD_ALIGN_PARAGRAPH.CENTER, size=10.5, space_after=0, line_spacing=1.15
    )

    doc.save(DOCX_PATH)
    print(f"[OK] Termo editável salvo em: {DOCX_PATH}")


if __name__ == "__main__":
    build_termo()
