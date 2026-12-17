# -*- coding: utf-8 -*-
"""
Gerador do ANEXO I – TABELA DE PONTUAÇÃO (AVALIAÇÃO DE CURRÍCULO LATTES)
Edital de Seleção PPGESE-UFRPE (2027.1 Extra)
Preenche apenas os itens compatíveis extraídos da ficha anterior (PPGEE/UFPB),
mantendo o documento totalmente editável em .docx.
"""

import os
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOCX_PATH = os.path.join(BASE_DIR, "Anexo_I_Tabela_Pontuacao_Lattes_PPGESE_2027.docx")


def set_cell_shading(cell, fill_hex: str) -> None:
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_table_borders(table, color="334155", sz="4") -> None:
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def add_p(doc, text, align=WD_ALIGN_PARAGRAPH.LEFT, bold=False, italic=False, size=11, space_before=0, space_after=3, line_spacing=1.15):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = line_spacing
    run = p.add_run(text)
    run.font.name = "Arial"
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    return p


def build_anexo_i():
    doc = Document()

    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(2.0)
        section.right_margin = Cm(2.0)

    # Cabeçalho institucional conforme Edital PPGESE-UFRPE
    add_p(doc, "UNIVERSIDADE FEDERAL RURAL DE PERNAMBUCO (UFRPE)", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=11, space_after=1)
    add_p(doc, "PRÓ-REITORIA DE PÓS-GRADUAÇÃO DA UFRPE", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=10.5, space_after=1)
    add_p(doc, "UNIDADE ACADÊMICA DO CABO DE SANTO AGOSTINHO (UACSA)", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=10.5, space_after=1)
    add_p(doc, "PROGRAMA DE PÓS-GRADUAÇÃO EM ENGENHARIA DE SISTEMAS DE ENERGIA (PPGESE)", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=10.5, space_after=8)

    add_p(doc, "ANEXO I – TABELA DE PONTUAÇÃO (AVALIAÇÃO DE CURRÍCULO LATTES)", align=WD_ALIGN_PARAGRAPH.LEFT, bold=True, size=11.5, space_after=6)

    # Identificação do Candidato
    add_p(doc, "Candidato(a): JOSÉ ALBÉRICO ROCHA DA SILVA", bold=True, size=10.5, space_after=2)
    add_p(doc, "Processo Seletivo: Edital de Seleção PPGESE-UFRPE (2027.1 Extra) — Nível: Mestrado", size=10, space_after=8)

    # Linhas oficiais do ANEXO I (pág. 5 do Edital PPGESE-UFRPE 2027.1 Extra)
    rows_data = [
        [
            "Atividade/Produção",
            "Pontuação (Edital)",
            "Quantidade / Comprovação",
            "Pontos Obtidos"
        ],
        [
            "Participação em PIBIC/PIC/PIBIT em temas afins ao programa*",
            "1 por semestre\n(Máximo 4 pontos)",
            "0",
            "0,00"
        ],
        [
            "Participação em PET/Monitoria em disciplinas afins ao programa*",
            "0,5 por semestre\n(Máximo 3 pontos)",
            "0 [Verificar Fl. 11]*",
            "0,00"
        ],
        [
            "Curso de especialização lato sensu em temas afins ao programa*",
            "1,5 por curso\n(Máximo 3 pontos)",
            "0",
            "0,00"
        ],
        [
            "Curso técnico com carga horária igual ou superior a 1000 h em temas afins ao programa*",
            "0,5 por curso\n(Máximo 0,5 ponto)",
            "1 curso\n(Téc. Redes de Computadores — confirmar CH >= 1000 h)",
            "0,50"
        ],
        [
            "Artigos (1º ou 2º autor) em periódicos indexados nas bases Web of Science, Scopus ou SciELO, DOI Crossref, Crossref ou revistas classificadas pela CAPES como Qualis A1-B2 (na área da CAPES – ENGENHARIAS IV), revistas com fator de impacto maior ou igual a 1 (um), ou patentes e copyright em temas afins ao programa*",
            "2,0 por produção",
            "0",
            "0,00"
        ],
        [
            "Artigos (3º autor em diante) em periódicos indexados nas bases Web of Science, Scopus ou SciELO, DOI Crossref, Crossref ou revistas classificadas pela CAPES como Qualis A1-B2 (na área da CAPES – ENGENHARIAS IV), revistas com fator de impacto maior ou igual a 1 (um), ou patentes e copyright em temas afins ao programa*",
            "0,5 por produção",
            "0",
            "0,00"
        ],
        [
            "Artigos completos publicados em periódicos não indexados ou em congressos, ou capítulo e/ou livro, em temas afins ao programa*",
            "0,5 por produção",
            "0",
            "0,00"
        ],
        [
            "Disciplinas aprovadas em cursos de pós-graduação stricto sensu (mestrado ou doutorado acadêmicos) em temas afins ao programa*",
            "0,5 por disciplina",
            "0",
            "0,00"
        ],
        [
            "Apresentação de trabalhos em congressos, conferências e Workshops de âmbito regional, nacional ou internacional em temas afins ao programa*",
            "0,25 por apresentação",
            "0",
            "0,00"
        ],
        [
            "Premiação recebida (láurea acadêmica, menções honrosas a trabalhos ou similares) em temas afins ao programa*",
            "1,5 por premiação",
            "0",
            "0,00"
        ],
        [
            "Experiência profissional em áreas afins ao programa*",
            "0,5 por ano de experiência\n(Máximo de 5 anos)",
            "> 25 anos em Engenharia na indústria\n(Aplica-se o teto de 5 anos)",
            "2,50"
        ],
    ]

    table = doc.add_table(rows=len(rows_data) + 1, cols=4)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table)

    col_widths = [Cm(8.7), Cm(3.1), Cm(3.4), Cm(1.8)]

    for r_idx, row_vals in enumerate(rows_data):
        row = table.rows[r_idx]
        for c_idx, val in enumerate(row_vals):
            cell = row.cells[c_idx]
            cell.width = col_widths[c_idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if (c_idx == 0 and r_idx > 0) else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.08
            run = p.add_run(val)
            run.font.name = "Arial"
            run.font.size = Pt(8.8 if r_idx > 0 else 9.2)
            if r_idx == 0:
                set_cell_shading(cell, "1E3A8A")
                run.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)
            elif r_idx in (4, 11):
                set_cell_shading(cell, "EFF6FF")
                if c_idx == 3:
                    run.bold = True

    # Linha final de total (fiel ao rodapé da tabela do Anexo I)
    total_row = table.rows[len(rows_data)]
    merged = total_row.cells[0].merge(total_row.cells[2])
    p_tot = merged.paragraphs[0]
    p_tot.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_tot.paragraph_format.space_before = Pt(3)
    p_tot.paragraph_format.space_after = Pt(3)
    r_tot = p_tot.add_run("A pontuação será computada até o limite máximo de 10 pontos — TOTAL OBTIDO:")
    r_tot.font.name = "Arial"
    r_tot.font.size = Pt(9.2)
    r_tot.bold = True
    set_cell_shading(merged, "E2E8F0")

    c_val = total_row.cells[3]
    c_val.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    p_val = c_val.paragraphs[0]
    p_val.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_val.paragraph_format.space_before = Pt(3)
    p_val.paragraph_format.space_after = Pt(3)
    r_val = p_val.add_run("3,00")
    r_val.font.name = "Arial"
    r_val.font.size = Pt(9.5)
    r_val.bold = True
    set_cell_shading(c_val, "E2E8F0")

    # Nota de rodapé oficial do Anexo I (transcrição fiel)
    add_p(
        doc,
        "* Serão considerados temas afins ao programa aqueles que contemplam as especificidades no âmbito da atuação "
        "da câmara de ENGENHARIAS IV-CAPES e principalmente considerando área de atuação e as respectivas linhas de "
        "pesquisa do PPGESE-UFRPE, mas também consideram a interdisciplinaridade envolvida na investigação das relações "
        "a temática de sistemas de energia e também são considerados temas afins estudos que possuam aplicação, direta "
        "ou indireta com PPGESE-UFRPE.",
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=8.5, space_before=6, space_after=8, line_spacing=1.12
    )

    # Notas de conferência para o candidato (editáveis / removíveis antes do envio)
    add_p(doc, "NOTAS DE CONFERÊNCIA PARA O CANDIDATO (REMOVER ANTES DO ENVIO FINAL, SE DESEJAR):", bold=True, size=8.8, space_before=2, space_after=2)
    notas = [
        "1. Atividade Extracurricular (Fl. 11 da ficha UFPB — 3,20 pts): corresponde a 8 meses em atividade de 0,4 pt/mês (Monitoria/Tutoria/Extensão). No PPGESE-UFRPE, pontua apenas PET ou Monitoria em disciplina afim (0,5 pt/semestre). Se o comprovante for de Monitoria, atualize a linha 2 para 1 ou 2 semestres (+0,50 ou +1,00 pt); se for Extensão/Tutoria, mantenha 0,00.",
        "2. Curso Técnico em Redes de Computadores: confirme no diploma/histórico que a carga horária é igual ou superior a 1000 h (exigência expressa do Anexo I). Cursos de aperfeiçoamento (>= 40 h) não pontuam neste edital e foram excluídos.",
        "3. Sem corte temporal de produção: diferentemente da UFPB (2024–2026), o PPGESE-UFRPE não restringe o ano de publicação de artigos, congressos, apresentações ou premiações. Caso possua comprovantes anteriores a 2024 cadastrados no Lattes, adicione-os.",
        "4. Histórico Escolar (NH): avaliado separadamente na fórmula NF = 0,25*NH + 0,25*NCV + 0,50*NP (não integra o Anexo I). Verifique no histórico da UFCG se o CRE oficial é 7,53 ou 7,75.",
    ]
    for n in notas:
        add_p(doc, n, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=8.3, space_after=2, line_spacing=1.10)

    # Assinatura
    add_p(doc, "____________________________________________________", align=WD_ALIGN_PARAGRAPH.CENTER, size=10, space_before=14, space_after=1)
    add_p(doc, "JOSÉ ALBÉRICO ROCHA DA SILVA — Candidato", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=9.5, space_after=0)

    doc.save(DOCX_PATH)
    print(f"[OK] Anexo I editável salvo em: {DOCX_PATH}")


if __name__ == "__main__":
    build_anexo_i()
