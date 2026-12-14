# -*- coding: utf-8 -*-
"""
Gerador oficial do Pré-Projeto de Pesquisa — PPGESE/UFRPE (Edital 2027.1 Extra)
Segue rigorosamente as especificações do ANEXO III:
- Até 8 páginas (incluindo folha de rosto, figura, tabela e referências)
- Resumo em parágrafo único com no máximo 150 palavras
- Fonte: Arial 12 | Margens: sup/esq 3 cm, inf/dir 2 cm
- Recuo de parágrafo: 1,0 cm | Espaçamento entre linhas: 1,5
- Citações e Referências: ABNT vigente no formato numérico
"""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FIG_PATH = os.path.join(BASE_DIR, "fig_arquitetura.png")
DOCX_PATH = os.path.join(BASE_DIR, "Pre_Projeto_PPGESE_UFRPE_2027.docx")
MD_PATH = os.path.join(BASE_DIR, "pre_projeto_ppgese.md")


def gerar_figura_arquitetura(output_path: str) -> None:
    """Gera diagrama de blocos limpo da arquitetura proposta em alta resolução."""
    fig, ax = plt.subplots(figsize=(10.5, 4.6), dpi=300)
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 4.6)
    ax.axis("off")

    def draw_box(x, y, w, h, title, subtitle, fc, ec, title_color="#0F172A"):
        box = patches.FancyBboxPatch(
            (x, y), w, h,
            boxstyle="round,pad=0.06,rounding_size=0.10",
            facecolor=fc, edgecolor=ec, linewidth=1.6
        )
        ax.add_patch(box)
        ax.text(
            x + w / 2, y + h * 0.64, title,
            ha="center", va="center", fontsize=8.8, fontweight="bold",
            fontfamily="Arial", color=title_color
        )
        ax.text(
            x + w / 2, y + h * 0.28, subtitle,
            ha="center", va="center", fontsize=7.4,
            fontfamily="Arial", color="#334155"
        )

    # Cores sóbrias (estilo IEEE)
    c_pv_fc, c_pv_ec = "#FEF9C3", "#CA8A04"
    c_conv_fc, c_conv_ec = "#E0F2FE", "#0369A1"
    c_bus_fc, c_bus_ec = "#1E3A8A", "#0F172A"
    c_ev_fc, c_ev_ec = "#DCFCE7", "#15803D"
    c_grid_fc, c_grid_ec = "#F1F5F9", "#475569"
    c_ctrl_fc, c_ctrl_ec = "#EDE9FE", "#6D28D9"

    # Fontes / Cargas (Esquerda)
    draw_box(0.2, 3.25, 2.0, 1.0, "Arranjo Fotovoltaico", "200–300 V MPP\n(Perfis Nordeste/PE)", c_pv_fc, c_pv_ec)
    draw_box(0.2, 1.85, 2.0, 1.0, "Bateria do VE", "250–350 V CC\n(Modos G2V / V2G)", c_ev_fc, c_ev_ec)

    # Conversores Porta 1 e Porta 2 (Centro-Esquerda)
    draw_box(2.75, 3.25, 2.15, 1.0, "Porta 1: CC–CC Boost", "Unidirecional\nMPPT IncCond Adaptativo", c_conv_fc, c_conv_ec)
    draw_box(2.75, 1.85, 2.15, 1.0, "Porta 2: CC–CC Bidir.", "Half-Bridge Buck-Boost\nControle Cascata CC/CV", c_conv_fc, c_conv_ec)

    # Barramento CC Comum (Vertical Central)
    bus = patches.FancyBboxPatch(
        (5.4, 1.75), 0.72, 2.6,
        boxstyle="round,pad=0.04,rounding_size=0.08",
        facecolor=c_bus_fc, edgecolor=c_bus_ec, linewidth=1.8
    )
    ax.add_patch(bus)
    ax.text(
        5.76, 3.05, "BARRAMENTO CC\nCOMUM\n(Vdc = 400 V)",
        ha="center", va="center", rotation=90, fontsize=8.3,
        fontweight="bold", fontfamily="Arial", color="white"
    )

    # Porta 3 e Rede (Direita)
    draw_box(6.65, 2.55, 1.95, 1.0, "Porta 3: Ponte Completa", "Inversor/Retificador Bidir.\n+ Filtro LCL", c_conv_fc, c_conv_ec)
    draw_box(9.05, 2.55, 1.28, 1.0, "Rede BT (PCC)", "220 Vrms / 60 Hz\nIEEE 519 / PRODIST", c_grid_fc, c_grid_ec)

    # Camada de Supervisão e Controle (Base)
    draw_box(
        1.75, 0.25, 7.2, 0.95,
        "Camada de Controle Coordenado Multimodo (MATLAB/Simulink · Discretização Domínio z)",
        "Modos: M1 (FV→VE) | M2 (FV+Rede→VE) | M3 (FV→VE+Rede) | M4 (VE→Rede/V2G)  •  SOGI-PLL + PI (Vdc) + PR (3ª, 5ª, 7ª harm.)",
        c_ctrl_fc, c_ctrl_ec, title_color="#4C1D95"
    )

    # Setas de Fluxo de Potência
    arrow_uni = dict(arrowstyle="-|>", color="#0F172A", lw=1.6, mutation_scale=12)
    arrow_bi = dict(arrowstyle="<|-|>", color="#0F172A", lw=1.6, mutation_scale=12)

    ax.annotate("", xy=(2.70, 3.75), xytext=(2.25, 3.75), arrowprops=arrow_uni)
    ax.annotate("", xy=(5.35, 3.75), xytext=(4.95, 3.75), arrowprops=arrow_uni)

    ax.annotate("", xy=(2.70, 2.35), xytext=(2.25, 2.35), arrowprops=arrow_bi)
    ax.annotate("", xy=(5.35, 2.35), xytext=(4.95, 2.35), arrowprops=arrow_bi)

    ax.annotate("", xy=(6.60, 3.05), xytext=(6.16, 3.05), arrowprops=arrow_bi)
    ax.annotate("", xy=(9.00, 3.05), xytext=(8.65, 3.05), arrowprops=arrow_bi)

    # Setas de Controle (Tracejadas)
    ctrl_arrow = dict(arrowstyle="-|>", color="#6D28D9", lw=1.2, ls="--", mutation_scale=10)
    ax.annotate("", xy=(3.82, 1.80), xytext=(3.82, 1.25), arrowprops=ctrl_arrow)
    ax.annotate("", xy=(7.62, 2.50), xytext=(7.62, 1.25), arrowprops=ctrl_arrow)
    ax.annotate("", xy=(5.76, 1.70), xytext=(5.76, 1.25), arrowprops=dict(arrowstyle="<|-", color="#6D28D9", lw=1.2, ls="--", mutation_scale=10))
    # Linha lateral para Porta 1
    ax.plot([2.55, 2.55, 2.72], [1.25, 3.45, 3.45], color="#6D28D9", lw=1.2, ls="--")
    ax.annotate("", xy=(2.73, 3.45), xytext=(2.60, 3.45), arrowprops=ctrl_arrow)

    plt.tight_layout(pad=0.1)
    plt.savefig(output_path, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def set_cell_shading(cell, fill_hex: str) -> None:
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_table_borders(table, color="94A3B8", sz="4") -> None:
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


def add_body_p(doc, text, indent=1.0, align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, italic=False, space_after=4, space_before=0, line_spacing=1.5, font_size=12):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.first_line_indent = Cm(indent)
    pf.line_spacing = line_spacing
    pf.space_after = Pt(space_after)
    pf.space_before = Pt(space_before)
    run = p.add_run(text)
    run.font.name = "Arial"
    run.font.size = Pt(font_size)
    run.bold = bold
    run.italic = italic
    return p


def add_section_heading(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.first_line_indent = Cm(0)
    pf.line_spacing = 1.5
    pf.space_before = Pt(8)
    pf.space_after = Pt(4)
    pf.keep_with_next = True
    run = p.add_run(text)
    run.font.name = "Arial"
    run.font.size = Pt(12)
    run.bold = True
    return p


def add_labeled_p(doc, label, text, indent=1.0, space_after=3):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.first_line_indent = Cm(indent)
    pf.line_spacing = 1.5
    pf.space_after = Pt(space_after)
    pf.space_before = Pt(0)
    r1 = p.add_run(label)
    r1.font.name = "Arial"
    r1.font.size = Pt(12)
    r1.bold = True
    r2 = p.add_run(text)
    r2.font.name = "Arial"
    r2.font.size = Pt(12)
    return p


def build_document():
    gerar_figura_arquitetura(FIG_PATH)

    TITULO = (
        "Modelagem, Controle Coordenado e Análise Técnico-Energética de um Sistema "
        "de Conversão Fotovoltaico em Barramento CC Comum para Recarga de Veículos "
        "Elétricos com Foco em Eficiência e Qualidade da Energia"
    )
    CANDIDATO = "José Albérico Rocha da Silva"

    RESUMO = (
        "A expansão dos veículos elétricos (VEs) impõe desafios de eficiência e qualidade da energia às redes "
        "de distribuição. Embora o Nordeste brasileiro apresente elevada irradiação solar, estações de recarga "
        "fotovoltaicas convencionais operam em acoplamento CA, acumulando perdas por dupla conversão (CC–CA–CC) "
        "e dificultando o controle harmônico. Este pré-projeto, vinculado à Linha de Pesquisa Eficiência & "
        "Qualidade da Energia do PPGESE-UFRPE, propõe a modelagem, o controle coordenado multimodo e a análise "
        "técnico-energética de uma arquitetura de conversão fotovoltaica em barramento CC comum de baixa "
        "potência (3,3–7,4 kW) para recarga de VEs conectada à rede elétrica. Mediante simulações quantitativas "
        "em MATLAB/Simulink sob perfis de irradiância de Pernambuco, avaliam-se ganhos de eficiência frente ao "
        "acoplamento CA, conformidade normativa (IEEE Std 519-2022 e PRODIST Módulo 8), discretização das "
        "malhas e viabilidade técnico-econômica."
    )

    palavras_resumo = len(RESUMO.split())
    assert palavras_resumo <= 150, f"Resumo excedeu 150 palavras: {palavras_resumo}"
    print(f"[CHECK] Resumo: {palavras_resumo} palavras (limite <= 150 OK)")

    doc = Document()

    # Configuração de Página (Anexo III: A4, margens sup/esq 3cm, inf/dir 2cm)
    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(3.0)
        section.left_margin = Cm(3.0)
        section.bottom_margin = Cm(2.0)
        section.right_margin = Cm(2.0)

    # Estilo Normal padrão
    normal = doc.styles["Normal"]
    normal.font.name = "Arial"
    normal.font.size = Pt(12)

    # =========================================================================
    # PÁGINA 1: FOLHA DE ROSTO (Rigidamente conforme ANEXO III)
    # =========================================================================
    header_lines = [
        "UNIVERSIDADE FEDERAL RURAL DE PERNAMBUCO",
        "UNIDADE ACADÊMICA DO CABO DE SANTO AGOSTINHO",
        "PROGRAMA DE PÓS-GRADUAÇÃO EM ENGENHARIA DE SISTEMAS DE ENERGIA",
        "PRÉ-PROJETO DE PESQUISA",
    ]
    for idx, line in enumerate(header_lines):
        add_body_p(
            doc, line, indent=0, align=WD_ALIGN_PARAGRAPH.CENTER,
            bold=True, space_after=4 if idx < 3 else 36, line_spacing=1.5
        )

    add_body_p(
        doc, TITULO, indent=0, align=WD_ALIGN_PARAGRAPH.CENTER,
        bold=True, space_after=36, line_spacing=1.5
    )

    # Bloco de submissão recuado à direita (como no Anexo III)
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p_sub.paragraph_format
    pf.left_indent = Cm(7.0)
    pf.first_line_indent = Cm(0)
    pf.line_spacing = 1.5
    pf.space_after = Pt(28)
    r_sub = p_sub.add_run(
        "Projeto de pesquisa submetido à apreciação da Comissão de Seleção do Programa "
        "de Pós-Graduação em Engenharia de Sistemas de Energia (PPGESE), estabelecido pelo "
        "Edital de Seleção PPGESE-UFRPE (2027.1 Extra), para o processo seletivo do curso de "
        "Mestrado em Engenharia de Sistemas de Energia da Unidade Acadêmica do Cabo de Santo "
        "Agostinho da Universidade Federal Rural de Pernambuco."
    )
    r_sub.font.name = "Arial"
    r_sub.font.size = Pt(12)

    # Área e Linha de Pesquisa (alinhadas ao bloco central/direito conforme Anexo III)
    area_lines = [
        "Área: Sistemas de Energia",
        "Linha de pesquisa:",
        "(   ) Energy Informatics",
        "( X ) Eficiência & Qualidade da Energia",
    ]
    for idx, line in enumerate(area_lines):
        p_a = doc.add_paragraph()
        p_a.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pfa = p_a.paragraph_format
        pfa.left_indent = Cm(7.0)
        pfa.first_line_indent = Cm(0)
        pfa.line_spacing = 1.5
        pfa.space_after = Pt(2 if idx < 3 else 42)
        ra = p_a.add_run(line)
        ra.font.name = "Arial"
        ra.font.size = Pt(12)
        if "Energy Informatics" in line:
            ra.italic = True

    add_body_p(doc, "CANDIDATO(A):", indent=0, align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, space_after=6)
    add_body_p(doc, CANDIDATO, indent=0, align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, space_after=0)

    doc.add_page_break()

    # =========================================================================
    # PÁGINA 2 EM DIANTE: CORPO DO PRÉ-PROJETO (SEÇÕES DO ANEXO III)
    # =========================================================================

    # RESUMO
    add_section_heading(doc, "RESUMO")
    add_body_p(doc, RESUMO, indent=1.0, space_after=6)

    # I. IDENTIFICAÇÃO E CARACTERIZAÇÃO DO PROBLEMA (JUSTIFICATIVA)
    add_section_heading(doc, "I. IDENTIFICAÇÃO E CARACTERIZAÇÃO DO PROBLEMA (JUSTIFICATIVA)")
    add_body_p(
        doc,
        "A transição energética global e a eletrificação crescente do setor de transportes têm impulsionado "
        "a inserção simultânea de geração solar fotovoltaica (FV) distribuída e de estações de recarga de "
        "veículos elétricos (VEs) nas redes de distribuição de baixa tensão [1, 2]. Nesse cenário, o presente "
        "projeto delimita como objeto de investigação a modelagem, o controle coordenado multimodo e a "
        "análise técnico-energética de um sistema de conversão fotovoltaico em barramento CC comum de baixa "
        "potência (3,3 kW a 7,4 kW) destinado à recarga de VEs conectado à rede elétrica. A proposta articula-se "
        "diretamente à Área de Concentração Sistemas de Energia (Energia e Sustentabilidade) e à Linha de "
        "Pesquisa L2 – Eficiência & Qualidade da Energia do PPGESE-UFRPE, ao atacar simultaneamente a redução "
        "de perdas na conversão eletroeletrônica e a conformidade dos indicadores de qualidade da energia no "
        "ponto de acoplamento comum (PCC)."
    )
    add_body_p(
        doc,
        "A relevância científica, tecnológica e regional do estudo justifica-se por dois gargalos práticos "
        "interligados. Primeiro, embora o Nordeste brasileiro e o estado de Pernambuco disponham de elevada "
        "irradiação solar, as instalações convencionais de recarga solar de baixa potência operam majoritariamente "
        "em acoplamento CA, impondo dupla conversão redundante (CC–CA no inversor solar e CA–CC no carregador "
        "do VE), o que acumula perdas energéticas e limita o aproveitamento direto da geração renovável [3, 4]. "
        "Segundo, o caráter não linear dos carregadores de VEs aliado à intermitência fotovoltaica pode elevar "
        "a distorção harmônica de corrente e provocar flutuações de tensão na rede de distribuição, exigindo "
        "estratégias de controle capazes de atender conjuntamente à norma IEEE Std 519-2022 [5] e ao Módulo 8 "
        "do PRODIST da ANEEL [6]. Adicionalmente, soluções comerciais em acoplamento CC disponíveis no mercado "
        "costumam ser proprietárias ou voltadas à alta potência, evidenciando a necessidade de arquiteturas "
        "abertas, enxutas e tecnicamente avaliadas para o contexto brasileiro."
    )
    add_labeled_p(
        doc,
        "Questão de Pesquisa: ",
        "Em que medida uma arquitetura de conversão fotovoltaica em barramento CC comum de baixa potência "
        "(3,3–7,4 kW), operada por uma estratégia de controle coordenado multimodo, supera a arquitetura "
        "convencional de acoplamento CA em eficiência global de recarga de veículos elétricos e viabilidade "
        "técnico-energética, mantendo os indicadores de qualidade da energia no ponto de acoplamento comum "
        "dentro dos limites da norma IEEE Std 519-2022 e do PRODIST Módulo 8 sob variações dinâmicas de "
        "irradiância e demanda?"
    )

    # II. FUNDAMENTAÇÃO TEÓRICA
    add_section_heading(doc, "II. FUNDAMENTAÇÃO TEÓRICA")
    add_body_p(
        doc,
        "A literatura recente em Eletrônica de Potência destaca os conversores multiporta em barramento CC "
        "comum como alternativa promissora para integrar geração renovável, armazenamento de energia e cargas "
        "veiculares com menor número de estágios de conversão. Bhattacharjee, Kutkut e Batarseh [3] classificam "
        "as topologias multiporta (isoladas e não isoladas), demonstrando que o compartilhamento de um barramento "
        "CC intermediário reduz perdas acumuladas e favorece o gerenciamento centralizado do fluxo de potência. "
        "De forma complementar, Varzaneh et al. [7] investigam topologias multiporta voltadas à redução da "
        "contagem de componentes entre módulos FV, baterias e a rede elétrica, enquanto Safayatullah et al. [1] "
        "consolidam uma revisão abrangente sobre conversores e métodos de controle para recarga de VEs com "
        "capacidade bidirecional Grid-to-Vehicle (G2V) e Vehicle-to-Grid (V2G)."
    )
    add_body_p(
        doc,
        "No tocante à integração com redes de distribuição e microrredes, Tirunagari, Gu e Meegahapola [2] "
        "demonstram que arquiteturas com barramento CC flexível ampliam a sinergia entre geração fotovoltaica "
        "e recarga inteligente de VEs. Estudos recentes avançaram em topologias específicas: Meikap et al. [4] "
        "propuseram um conversor multiporta isolado para estações de recarga conectadas à rede; Kougioulis et "
        "al. [8] desenvolveram um conversor CC–CC multiporta isolado para carregadores embarcados (on-board); "
        "e Lukianov et al. [9] apresentaram arquiteturas multiporta escaláveis para recarga bidirecional em "
        "redes CC. Por outro lado, Abuelrub et al. [10] analisaram a viabilidade técnica da inserção de VEs "
        "em microrredes com geração solar, evidenciando restrições operacionais na rede de suprimento."
    )
    add_body_p(
        doc,
        "Contudo, a análise crítica desse estado da arte revela três lacunas relevantes: (i) estudos focados "
        "em topologias multiporta [4, 8, 9] raramente verificam de forma conjunta a conformidade regulatória "
        "no PCC sob a norma internacional IEEE Std 519-2022 [5] — atualizada para recursos baseados em "
        "inversores — e o PRODIST Módulo 8 [6]; (ii) estudos em nível de microrrede [10] geralmente omitem a "
        "modelagem dinâmica chaveada dos conversores e das malhas de controle sob transitórios rápidos de "
        "irradiância; e (iii) carecem benchmarks quantitativos diretos entre barramento CC comum e acoplamento "
        "CA em baixa potência (3,3–7,4 kW) que integrem eficiência elétrica, qualidade da energia e viabilidade "
        "técnico-econômica sob perfis solarimétricos do Nordeste brasileiro. É exatamente nessa interseção que "
        "esta pesquisa se posiciona."
    )

    # III. OBJETIVO GERAL E ESPECÍFICOS
    add_section_heading(doc, "III. OBJETIVO GERAL E ESPECÍFICOS")
    add_labeled_p(
        doc,
        "Objetivo Geral: ",
        "Modelar, projetar a estratégia de controle coordenado multimodo e avaliar, sob os aspectos de "
        "eficiência energética, qualidade da energia e viabilidade técnico-econômica, um sistema de conversão "
        "fotovoltaico em barramento CC comum de baixa potência (3,3–7,4 kW) para recarga de veículos elétricos "
        "conectado à rede de distribuição, comparando seu desempenho ao da arquitetura convencional de acoplamento CA."
    )
    add_labeled_p(doc, "Objetivos Específicos:", "", space_after=2)
    objetivos = [
        "a) Realizar revisão sistemática da literatura sobre conversores multiporta em barramento CC comum, estratégias de controle multimodo e requisitos das normas IEEE Std 519-2022 e PRODIST Módulo 8;",
        "b) Desenvolver a modelagem matemática e computacional dos estágios de potência (conversor CC–CC Boost fotovoltaico, conversor CC–CC bidirecional para o VE e inversor/retificador ponte completa com filtro LCL) integrados em barramento CC comum de 400 V, bem como do modelo baseline em acoplamento CA;",
        "c) Projetar e sintonizar a estratégia de controle coordenado multimodo (MPPT por Condutância Incremental adaptativo, controle em cascata CC/CV, sincronismo SOGI-PLL, regulação de tensão CC e controle Proporcional-Ressonante com compensação harmônica);",
        "d) Simular e comparar o desempenho dinâmico e em regime permanente das arquiteturas CC e CA sob perfis de irradiância típicos de Pernambuco/Nordeste e condições de rede ideal e distorcida;",
        "e) Analisar os ganhos de eficiência global, a conformidade harmônica no PCC, a discretização das malhas no domínio z (visando viabilidade de futura implementação digital) e os indicadores técnico-econômicos resultantes.",
    ]
    for obj in objetivos:
        add_body_p(doc, obj, indent=1.0, space_after=2)

    # IV. METODOLOGIA
    add_section_heading(doc, "IV. METODOLOGIA")
    add_body_p(
        doc,
        "A pesquisa caracteriza-se por uma abordagem quantitativa, de natureza aplicada, combinando pesquisa "
        "bibliográfica, modelagem analítica em espaço de estados e simulação computacional comparativa. O "
        "lócus de pesquisa compreende os laboratórios de Sistemas de Energia e Eletrônica de Potência da "
        "Unidade Acadêmica do Cabo de Santo Agostinho (UACSA/UFRPE). Por tratar-se de investigação centrada "
        "em sistemas eletroeletrônicos de potência via modelagem e simulação, não há envolvimento de "
        "participantes humanos. Como critérios de inclusão de escopo, adotam-se estações monofásicas de baixa "
        "potência (3,3–7,4 kW, 220 Vrms / 60 Hz) conectadas à rede BT; excluem-se eletropostos ultrarrápidos "
        "comerciais de alta potência, modelagem eletroquímica interna de células de lítio e plataformas de "
        "faturamento em nuvem."
    )
    add_body_p(
        doc,
        "A modelagem e as simulações serão conduzidas no ambiente MATLAB/Simulink (biblioteca Simscape "
        "Electrical), escolhido por integrar modelagem de conversores médios e chaveados, controle contínuo e "
        "discreto, análise espectral FFT (Powergui) e scripts de avaliação técnico-econômica (mantendo "
        "compatibilidade complementar com PLECS ou PSIM conforme diretriz do orientador). A Figura 1 ilustra "
        "a arquitetura modular de três portas acopladas ao barramento CC comum (Vdc = 400 V) e sua camada de "
        "controle coordenado multimodo."
    )

    # Figura 1
    p_fig = doc.add_paragraph()
    p_fig.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_fig.paragraph_format.first_line_indent = Cm(0)
    p_fig.paragraph_format.space_before = Pt(4)
    p_fig.paragraph_format.space_after = Pt(2)
    p_fig.paragraph_format.line_spacing = 1.0
    p_fig.add_run().add_picture(FIG_PATH, width=Cm(15.2))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.first_line_indent = Cm(0)
    p_cap.paragraph_format.space_before = Pt(0)
    p_cap.paragraph_format.space_after = Pt(6)
    p_cap.paragraph_format.line_spacing = 1.15
    rc1 = p_cap.add_run("Figura 1 – ")
    rc1.font.name = "Arial"
    rc1.font.size = Pt(10)
    rc1.bold = True
    rc2 = p_cap.add_run(
        "Arquitetura proposta de conversão fotovoltaica em barramento CC comum (3,3–7,4 kW) "
        "e camada de controle coordenado multimodo. Fonte: Elaboração própria."
    )
    rc2.font.name = "Arial"
    rc2.font.size = Pt(10)

    add_body_p(
        doc,
        "A camada supervisória coordena quatro modos operacionais: Modo 1 (FV→VE direto em CC, eliminando a "
        "dupla conversão), Modo 2 (FV+Rede→VE, recarga G2V complementar), Modo 3 (FV→VE+Rede, injeção de "
        "excedente) e Modo 4 (VE→Rede/V2G opcional em horário de ponta, respeitando limites de estado de carga). "
        "A construção e análise dos dados ocorrerão mediante quatro experimentos sistemáticos comparando a "
        "arquitetura proposta ao baseline em acoplamento CA sob idênticos parâmetros de perdas: (E1) eficiência "
        "global e decomposição de perdas de 25% a 100% de carga; (E2) resposta dinâmica sob degraus/rampas de "
        "irradiância e perfis solarimétricos públicos de Pernambuco (INPE/CRESESB), avaliando eficiência de "
        "MPPT (meta >= 98%), desvio de Vdc (<= ±5%) e tempo de acomodação (< 100 ms); (E3) análise espectral "
        "FFT no PCC em rede ideal e distorcida, verificando THDi < 5% (IEEE Std 519-2022 [5]), THDv e fator de "
        "potência >= 0,98 (PRODIST Módulo 8 [6]); e (E4) discretização das malhas no domínio z (método de "
        "Tustin, 10–20 kHz) associada à estimativa técnico-econômica anual de energia poupada (kWh/ano) e "
        "emissões evitadas de CO2."
    )

    # V. RESULTADOS ESPERADOS
    add_section_heading(doc, "V. RESULTADOS ESPERADOS")
    add_body_p(
        doc,
        "Espera-se demonstrar ganhos mensuráveis de eficiência global (estimados em 2 a 4 pontos percentuais "
        "no modo FV→VE) frente à arquitetura convencional em acoplamento CA, mantendo THDi inferior a 5%, "
        "fator de potência igual ou superior a 0,98 e regulação estável do barramento CC mesmo sob variações "
        "bruscas de irradiância. Do ponto de vista científico e de inovação, o projeto oferece uma modelagem "
        "aberta e reprodutível que integra projeto dinâmico de conversores multiporta, conformidade regulatória "
        "brasileira e avaliação técnico-econômica regional. Sob o aspecto acadêmico, fortalece a Linha L2 do "
        "PPGESE-UFRPE ao disponibilizar modelos computacionais úteis para futuras validações experimentais em "
        "bancada. Nos planos econômico, ambiental e social, a pesquisa contribui para reduzir perdas na recarga "
        "solar de VEs, ampliar a descarbonização da mobilidade e mitigar impactos harmônicos na rede pública "
        "em regiões de alta irradiação solar como Pernambuco."
    )
    add_body_p(
        doc,
        "Como produtos acadêmicos previstos, planeja-se: (i) defesa da Dissertação de Mestrado em até 24 meses; "
        "(ii) publicação de ao menos um trabalho completo em congresso nacional ou internacional da área "
        "(como COBEP ou CBA); (iii) submissão de um artigo científico a periódico indexado (Qualis A1–B2 em "
        "Engenharias IV, como IEEE Access, Energies ou Revista Eletrônica de Potência – SOBRAEP); e (iv) "
        "disponibilização de repositório aberto contendo os modelos e scripts de simulação documentados."
    )

    # VI. CRONOGRAMA
    add_section_heading(doc, "VI. CRONOGRAMA")
    add_body_p(
        doc,
        "A Tabela 1 apresenta o cronograma estruturado em nove metas ao longo de 24 meses (oito trimestres), "
        "respeitando os prazos regulamentares do PPGESE-UFRPE: Exame de Qualificação em até 12 meses (T4) e "
        "Defesa da Dissertação de Mestrado em até 24 meses (T8).",
        space_after=4
    )

    p_tcap = doc.add_paragraph()
    p_tcap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_tcap.paragraph_format.first_line_indent = Cm(0)
    p_tcap.paragraph_format.space_before = Pt(2)
    p_tcap.paragraph_format.space_after = Pt(3)
    p_tcap.paragraph_format.line_spacing = 1.15
    p_tcap.paragraph_format.keep_with_next = True
    rt1 = p_tcap.add_run("Tabela 1 – ")
    rt1.font.name = "Arial"
    rt1.font.size = Pt(10)
    rt1.bold = True
    rt2 = p_tcap.add_run("Cronograma de execução do Mestrado (24 meses / 8 trimestres).")
    rt2.font.name = "Arial"
    rt2.font.size = Pt(10)

    cronograma_rows = [
        ["Meta / Atividade", "T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8"],
        ["M1. Créditos em disciplinas e revisão sistemática da literatura", "X", "X", "X", "", "", "", "", ""],
        ["M2. Capacitação em MATLAB/Simulink e definição de parâmetros", "X", "X", "", "", "", "", "", ""],
        ["M3. Modelagem dos conversores (Barramento CC e Baseline CA)", "", "X", "X", "", "", "", "", ""],
        ["M4. Projeto e sintonia do controle coordenado multimodo", "", "", "X", "X", "", "", "", ""],
        ["M5. Redação e Exame de Qualificação (até 12 meses)", "", "", "", "X", "", "", "", ""],
        ["M6. Simulações dinâmicas completas (E1–E3: PE, IEEE 519, PRODIST)", "", "", "", "", "X", "X", "", ""],
        ["M7. Discretização (domínio z) e análise técnico-econômica (E4)", "", "", "", "", "", "X", "X", ""],
        ["M8. Submissão de artigos (congresso e periódico Qualis A1–B2)", "", "", "", "", "X", "", "X", "X"],
        ["M9. Redação final e Defesa da Dissertação (até 24 meses)", "", "", "", "", "", "", "X", "X"],
    ]

    table = doc.add_table(rows=len(cronograma_rows), cols=9)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table)

    col_widths = [Cm(8.6)] + [Cm(0.92)] * 8
    for r_idx, row_data in enumerate(cronograma_rows):
        row = table.rows[r_idx]
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.width = col_widths[c_idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p_cell = cell.paragraphs[0]
            p_cell.alignment = WD_ALIGN_PARAGRAPH.LEFT if (c_idx == 0 and r_idx > 0) else WD_ALIGN_PARAGRAPH.CENTER
            p_cell.paragraph_format.first_line_indent = Cm(0)
            p_cell.paragraph_format.space_before = Pt(2)
            p_cell.paragraph_format.space_after = Pt(2)
            p_cell.paragraph_format.line_spacing = 1.05
            run = p_cell.add_run(val)
            run.font.name = "Arial"
            run.font.size = Pt(9.5)
            if r_idx == 0:
                set_cell_shading(cell, "1E3A8A")
                run.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)
            else:
                if r_idx in (5, 9):
                    set_cell_shading(cell, "EFF6FF")
                    run.bold = True
                elif val == "X":
                    run.bold = True

    # VII. REFERÊNCIAS (ABNT vigente — formato numérico na ordem de citação)
    add_section_heading(doc, "VII. REFERÊNCIAS")

    referencias = [
        "[1] SAFAYATULLAH, M. et al. A Comprehensive Review of Power Converter Topologies and Control Methods for Electric Vehicle Fast Charging Applications. IEEE Access, v. 10, p. 40753–40793, 2022. DOI: 10.1109/ACCESS.2022.3166935.",
        "[2] TIRUNAGARI, S.; GU, M.; MEEGAHAPOLA, L. Reaping the Benefits of Smart Electric Vehicle Charging and Vehicle-to-Grid Technologies: Regulatory, Policy and Technical Aspects. IEEE Access, v. 10, p. 114657–114672, 2022. DOI: 10.1109/ACCESS.2022.3217983.",
        "[3] BHATTACHARJEE, A. K.; KUTKUT, N.; BATARSEH, I. Review of Multiport Converters for Solar and Energy Storage Integration. IEEE Transactions on Power Electronics, v. 34, n. 2, p. 1431–1445, fev. 2019. DOI: 10.1109/TPEL.2018.2858547.",
        "[4] MEIKAP, S. et al. A Multi-Port Converter System for Grid Tied Electric Vehicle Charging Station. In: IEEE INTERNATIONAL SYMPOSIUM ON POWER ELECTRONICS FOR DISTRIBUTED GENERATION SYSTEMS (PEDG), 13., 2022, Kiel. Anais [...]. IEEE, 2022. DOI: 10.1109/PEDG54999.2022.9923228.",
        "[5] INSTITUTE OF ELECTRICAL AND ELECTRONICS ENGINEERS. IEEE Std 519-2022: IEEE Standard for Harmonic Control in Electric Power Systems. New York: IEEE, 2022.",
        "[6] AGÊNCIA NACIONAL DE ENERGIA ELÉTRICA (ANEEL). Procedimentos de Distribuição de Energia Elétrica no Sistema Elétrico Nacional – PRODIST: Módulo 8 – Qualidade do Fornecimento de Energia Elétrica. Brasília, DF: ANEEL, revisão vigente.",
        "[7] VARZANEH, M. G. et al. Single-Stage Multi-Port Inverters/Converters for Renewable Energy and Storage Integration. IEEE Transactions on Power Electronics, v. 36, n. 7, p. 7769–7782, jul. 2021. DOI: 10.1109/TPEL.2020.3043372.",
        "[8] KOUGIOULIS, I. et al. An Isolated Multiport DC–DC Converter for Integrated Electric Vehicle On-Board Charger. IEEE Journal of Emerging and Selected Topics in Power Electronics, v. 11, n. 4, p. 4178–4198, ago. 2023. DOI: 10.1109/JESTPE.2023.3276048.",
        "[9] LUKIANOV, M. O. et al. Scalable Multiport DC-DC Converter for Bidirectional EV Charging in DC Traction Grids. IEEE Transactions on Circuits and Systems II: Express Briefs, v. 72, p. 968–972, jul. 2025. DOI: 10.1109/TCSII.2025.3572290.",
        "[10] ABUELRUB, A. et al. Feasibility Study for Electric Vehicle Usage in a Microgrid Integrated with Renewable Energy. IEEE Transactions on Transportation Electrification, v. 9, n. 3, p. 4306–4315, set. 2023. DOI: 10.1109/TTE.2023.3243237.",
    ]

    for ref in referencias:
        p_ref = doc.add_paragraph()
        p_ref.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf = p_ref.paragraph_format
        pf.first_line_indent = Cm(0)
        pf.line_spacing = 1.15
        pf.space_before = Pt(0)
        pf.space_after = Pt(4)
        run = p_ref.add_run(ref)
        run.font.name = "Arial"
        run.font.size = Pt(11)

    doc.save(DOCX_PATH)
    print(f"[OK] DOCX salvo em: {DOCX_PATH}")

    # Gera versão Markdown consolidada para leitura no GitHub
    md_content = f"""# {TITULO}

- **Instituição:** Universidade Federal Rural de Pernambuco (UFRPE) — UACSA — PPGESE
- **Edital:** Edital de Seleção PPGESE-UFRPE (2027.1 Extra)
- **Área:** Sistemas de Energia
- **Linha de Pesquisa:** `( X ) Eficiência & Qualidade da Energia`
- **Candidato:** {CANDIDATO}

---

## RESUMO ({palavras_resumo} palavras)

{RESUMO}

---

## I. IDENTIFICAÇÃO E CARACTERIZAÇÃO DO PROBLEMA (JUSTIFICATIVA)

Consulte o documento oficial formatado no padrão do Anexo III: `Pre_Projeto_PPGESE_UFRPE_2027.docx` / `Pre_Projeto_PPGESE_UFRPE_2027.pdf`.

## VII. REFERÊNCIAS (ABNT — Formato Numérico)

""" + "\n\n".join(referencias) + "\n"

    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"[OK] Resumo Markdown salvo em: {MD_PATH}")


if __name__ == "__main__":
    build_document()
