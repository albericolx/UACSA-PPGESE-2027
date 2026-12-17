# -*- coding: utf-8 -*-
"""
Gerador oficial do Pré-Projeto de Pesquisa — PPGESE/UFRPE (Edital 2027.1 Extra)
Versão revisada (Opção 1 — Enxugamento Inteligente e Prudente):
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
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FIG_PATH = os.path.join(BASE_DIR, "fig_arquitetura.png")
DOCX_PATH = os.path.join(BASE_DIR, "Pre_Projeto_PPGESE_UFRPE_2027.docx")
MD_PATH = os.path.join(BASE_DIR, "pre_projeto_ppgese.md")


def gerar_figura_arquitetura(output_path: str) -> None:
    """Gera diagrama de blocos limpo da arquitetura proposta (3 modos essenciais) em 300 DPI."""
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

    c_pv_fc, c_pv_ec = "#FEF9C3", "#CA8A04"
    c_conv_fc, c_conv_ec = "#E0F2FE", "#0369A1"
    c_bus_fc, c_bus_ec = "#1E3A8A", "#0F172A"
    c_ev_fc, c_ev_ec = "#DCFCE7", "#15803D"
    c_grid_fc, c_grid_ec = "#F1F5F9", "#475569"
    c_ctrl_fc, c_ctrl_ec = "#EDE9FE", "#6D28D9"

    # Fontes / Cargas (Esquerda)
    draw_box(0.2, 3.25, 2.0, 1.0, "Arranjo Fotovoltaico", "200–300 V MPP\n(Perfis Pernambuco)", c_pv_fc, c_pv_ec)
    draw_box(0.2, 1.85, 2.0, 1.0, "Bateria do VE", "250–350 V CC\n(Recarga G2V)", c_ev_fc, c_ev_ec)

    # Conversores Porta 1 e Porta 2
    draw_box(2.75, 3.25, 2.15, 1.0, "Porta 1: CC–CC Boost", "Unidirecional\nMPPT (IncCond / P&O)", c_conv_fc, c_conv_ec)
    draw_box(2.75, 1.85, 2.15, 1.0, "Porta 2: CC–CC Buck-Boost", "Estágio de Recarga\nControle Cascata CC/CV", c_conv_fc, c_conv_ec)

    # Barramento CC Comum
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
        "Camada de Controle Coordenado Multimodo (MATLAB/Simulink)",
        "Modos: M1 (FV→VE) | M2 (FV+Rede→VE) | M3 (FV→VE+Rede)  •  MPPT + CC/CV + PLL + Controle de Corrente/Vdc",
        c_ctrl_fc, c_ctrl_ec, title_color="#4C1D95"
    )

    # Setas de Fluxo de Potência
    arrow_uni = dict(arrowstyle="-|>", color="#0F172A", lw=1.6, mutation_scale=12)
    arrow_bi = dict(arrowstyle="<|-|>", color="#0F172A", lw=1.6, mutation_scale=12)

    ax.annotate("", xy=(2.70, 3.75), xytext=(2.25, 3.75), arrowprops=arrow_uni)
    ax.annotate("", xy=(5.35, 3.75), xytext=(4.95, 3.75), arrowprops=arrow_uni)

    # Fluxo Barramento -> Porta 2 -> Bateria VE (G2V)
    ax.annotate("", xy=(4.95, 2.35), xytext=(5.35, 2.35), arrowprops=arrow_uni)
    ax.annotate("", xy=(2.25, 2.35), xytext=(2.70, 2.35), arrowprops=arrow_uni)

    # Fluxo Bidirecional Barramento <-> Porta 3 <-> Rede
    ax.annotate("", xy=(6.60, 3.05), xytext=(6.16, 3.05), arrowprops=arrow_bi)
    ax.annotate("", xy=(9.00, 3.05), xytext=(8.65, 3.05), arrowprops=arrow_bi)

    # Setas de Controle (Tracejadas)
    ctrl_arrow = dict(arrowstyle="-|>", color="#6D28D9", lw=1.2, ls="--", mutation_scale=10)
    ax.annotate("", xy=(3.82, 1.80), xytext=(3.82, 1.25), arrowprops=ctrl_arrow)
    ax.annotate("", xy=(7.62, 2.50), xytext=(7.62, 1.25), arrowprops=ctrl_arrow)
    ax.annotate("", xy=(5.76, 1.70), xytext=(5.76, 1.25), arrowprops=dict(arrowstyle="<|-", color="#6D28D9", lw=1.2, ls="--", mutation_scale=10))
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
        "fotovoltaicas convencionais de baixa potência operam em acoplamento CA, acumulando perdas por dupla "
        "conversão (CC–CA–CC) e dificultando o controle harmônico. Este pré-projeto, vinculado à Linha de "
        "Pesquisa Eficiência & Qualidade da Energia do PPGESE-UFRPE, propõe a modelagem, o controle coordenado "
        "em três modos operacionais e a análise técnico-energética de uma arquitetura de conversão fotovoltaica "
        "em barramento CC comum (3,3–7,4 kW) para recarga de VEs conectada à rede elétrica. Mediante simulações "
        "quantitativas em MATLAB/Simulink sob perfis de irradiância de Pernambuco, avaliam-se ganhos de "
        "eficiência frente ao acoplamento CA, conformidade normativa (IEEE Std 519-2022 e PRODIST Módulo 8) "
        "e estimativa simplificada de energia poupada."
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
        "(3,3–7,4 kW), operada por uma estratégia de controle coordenado em três modos operacionais, supera a "
        "arquitetura convencional de acoplamento CA em eficiência global de recarga de veículos elétricos e "
        "desempenho técnico-energético, mantendo os indicadores de qualidade da energia no ponto de acoplamento "
        "comum dentro dos limites da norma IEEE Std 519-2022 e do PRODIST Módulo 8 sob variações dinâmicas de "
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
        "consolidam uma revisão abrangente sobre conversores e métodos de controle para recarga de VEs."
    )
    add_body_p(
        doc,
        "No tocante à integração com redes de distribuição e microrredes, Tirunagari, Gu e Meegahapola [2] "
        "demonstram que arquiteturas com barramento CC flexível ampliam a sinergia entre geração fotovoltaica "
        "e recarga inteligente de VEs. Estudos recentes avançaram em topologias específicas: Meikap et al. [4] "
        "propuseram um conversor multiporta isolado para estações de recarga conectadas à rede; Kougioulis et "
        "al. [8] desenvolveram um conversor CC–CC multiporta isolado para carregadores embarcados (on-board); "
        "e Lukianov et al. [9] apresentaram arquiteturas multiporta escaláveis para recarga em redes CC. Por "
        "outro lado, Abuelrub et al. [10] analisaram a viabilidade técnica da inserção de VEs em microrredes "
        "com geração solar, evidenciando restrições operacionais na rede de suprimento."
    )
    add_body_p(
        doc,
        "Contudo, a análise crítica desse estado da arte revela três lacunas relevantes: (i) estudos focados "
        "em topologias multiporta [4, 8, 9] raramente verificam de forma conjunta a conformidade regulatória "
        "no PCC sob a norma internacional IEEE Std 519-2022 [5] — atualizada para recursos baseados em "
        "inversores — e o PRODIST Módulo 8 [6]; (ii) estudos em nível de microrrede [10] geralmente omitem a "
        "modelagem dinâmica dos conversores e das malhas de controle sob transitórios rápidos de irradiância; "
        "e (iii) carecem benchmarks quantitativos diretos entre barramento CC comum e acoplamento CA em baixa "
        "potência (3,3–7,4 kW) que integrem eficiência elétrica e qualidade da energia sob perfis solarimétricos "
        "de Pernambuco. É exatamente nessa interseção que esta pesquisa se posiciona."
    )

    # III. OBJETIVO GERAL E ESPECÍFICOS
    add_section_heading(doc, "III. OBJETIVO GERAL E ESPECÍFICOS")
    add_labeled_p(
        doc,
        "Objetivo Geral: ",
        "Modelar, projetar a estratégia de controle coordenado e avaliar, sob os aspectos de eficiência "
        "energética e qualidade da energia, um sistema de conversão fotovoltaico em barramento CC comum de "
        "baixa potência (3,3–7,4 kW) para recarga de veículos elétricos conectado à rede de distribuição, "
        "comparando seu desempenho ao da arquitetura convencional de acoplamento CA."
    )
    add_labeled_p(doc, "Objetivos Específicos:", "", space_after=2)
    objetivos = [
        "a) Realizar revisão sistemática da literatura sobre conversores multiporta em barramento CC comum, estratégias de controle para integração FV–VE–Rede e requisitos normativos (IEEE Std 519-2022 e PRODIST Módulo 8);",
        "b) Desenvolver a modelagem matemática e computacional dos estágios de potência integrados em barramento CC comum de 400 V (conversor CC–CC Boost fotovoltaico, conversor CC–CC Buck-Boost para a bateria do VE e inversor/retificador ponte completa com filtro LCL), bem como do modelo baseline em acoplamento CA;",
        "c) Projetar e sintonizar a estratégia de controle coordenado para os três modos operacionais fundamentais (FV→VE, FV+Rede→VE e FV→VE+Rede), contemplando MPPT, controle CC/CV, sincronismo PLL, regulação do barramento CC e controle de corrente na interface com a rede;",
        "d) Simular e comparar quantitativamente o desempenho dinâmico e em regime permanente das arquiteturas CC e CA sob perfis de irradiância característicos de Pernambuco, avaliando ganhos de eficiência global, conformidade harmônica no PCC (IEEE Std 519-2022 e PRODIST Módulo 8) e estimativa simplificada de energia poupada.",
    ]
    for obj in objetivos:
        add_body_p(doc, obj, indent=1.0, space_after=3)

    # IV. METODOLOGIA
    add_section_heading(doc, "IV. METODOLOGIA")
    add_body_p(
        doc,
        "A pesquisa caracteriza-se por uma abordagem quantitativa, de natureza aplicada, combinando pesquisa "
        "bibliográfica, modelagem analítica em espaço de estados e simulação computacional comparativa. O "
        "lócus de pesquisa compreende os laboratórios de Sistemas de Energia e Eletrônica de Potência da "
        "Unidade Acadêmica do Cabo de Santo Agostinho (UACSA/UFRPE). Como critérios de inclusão do objeto de "
        "estudo, adotam-se estações monofásicas de recarga fotovoltaica de baixa potência (3,3–7,4 kW, "
        "220 Vrms / 60 Hz) conectadas à rede de distribuição em baixa tensão; como critérios de exclusão, "
        "desconsideram-se eletropostos ultrarrápidos comerciais de alta potência, operação bidirecional "
        "Vehicle-to-Grid (V2G — reservada a trabalhos futuros), modelagem eletroquímica interna de células "
        "de lítio e plataformas de faturamento em nuvem."
    )
    add_body_p(
        doc,
        "A modelagem e as simulações serão conduzidas no ambiente MATLAB/Simulink (biblioteca Simscape "
        "Electrical), escolhido por integrar modelagem de conversores médios e chaveados, sintonia de malhas "
        "de controle e análise espectral FFT (Powergui), mantendo compatibilidade complementar com PLECS ou "
        "PSIM conforme diretriz do orientador. Adotam-se topologias não isoladas de referência para "
        "isolamento paramétrico de perdas, reservando-se a incorporação de estágios com isolação galvânica "
        "em alta frequência a desdobramentos futuros. A Figura 1 ilustra a arquitetura modular de três portas "
        "acopladas ao barramento CC comum (Vdc = 400 V) e sua camada de controle coordenado."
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
        "e camada de controle coordenado nos três modos fundamentais. Fonte: Elaboração própria."
    )
    rc2.font.name = "Arial"
    rc2.font.size = Pt(10)

    add_body_p(
        doc,
        "A camada supervisória coordena três modos operacionais essenciais: Modo 1 (FV→VE direto em CC, "
        "eliminando a dupla conversão), Modo 2 (FV+Rede→VE, recarga G2V complementar quando a geração solar é "
        "insuficiente) e Modo 3 (FV→VE+Rede ou FV→Rede, injeção do excedente fotovoltaico na rede elétrica). "
        "A construção e análise dos dados ocorrerão por meio de três experimentos sistemáticos comparando a "
        "arquitetura proposta ao baseline em acoplamento CA sob idênticos parâmetros de perdas: (E1) eficiência "
        "global e decomposição de perdas em regime permanente (25% a 100% de carga); (E2) resposta dinâmica sob "
        "degraus/rampas de irradiância e perfis solarimétricos públicos de Pernambuco (INPE/CRESESB), avaliando "
        "eficiência de MPPT (meta >= 98%), regulação de Vdc (desvio <= ±5%) e suavidade nas transições entre "
        "modos; e (E3) análise espectral FFT no PCC verificando THDi < 5% (IEEE Std 519-2022 [5]), THDv e fator "
        "de potência >= 0,98 (PRODIST Módulo 8 [6]), complementada por estimativa simplificada anual da energia "
        "poupada (kWh/ano) e das emissões evitadas de CO2. Refinamentos como discretização das malhas no domínio "
        "z poderão ser avaliados como etapa complementar conforme evolução da orientação."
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
        "brasileira e análise técnico-energética com estimativa simplificada do benefício econômico decorrente "
        "da energia poupada. Sob o aspecto acadêmico, fortalece a Linha L2 do PPGESE-UFRPE ao disponibilizar "
        "modelos computacionais úteis para futuras validações experimentais em bancada. Nos planos econômico, "
        "ambiental e social, a pesquisa contribui para reduzir perdas na recarga solar de VEs, ampliar a "
        "descarbonização da mobilidade e mitigar impactos harmônicos na rede pública de distribuição."
    )
    add_body_p(
        doc,
        "Como produtos acadêmicos previstos, planeja-se: (i) defesa da Dissertação de Mestrado em até 24 meses; "
        "(ii) submissão de ao menos um artigo científico a periódico indexado da área de Engenharias IV (a ser "
        "definido em conjunto com o orientador); e (iii) disponibilização de repositório aberto contendo os "
        "modelos e scripts de simulação documentados para reprodutibilidade científica no PPGESE-UFRPE."
    )

    # VI. CRONOGRAMA (Com margem real de segurança pós-qualificação e 6 meses finais para consolidação/defesa)
    add_section_heading(doc, "VI. CRONOGRAMA")
    add_body_p(
        doc,
        "A Tabela 1 apresenta o cronograma estruturado em oito metas ao longo de 24 meses (oito trimestres), "
        "respeitando os prazos regulamentares do PPGESE-UFRPE — Exame de Qualificação em até 12 meses (T4) e "
        "Defesa da Dissertação em até 24 meses (T8) — e incorporando margem de segurança para ajustes "
        "pós-qualificação e consolidação final.",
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
        ["M4. Projeto e sintonia do controle coordenado (3 modos)", "", "", "X", "X", "", "", "", ""],
        ["M5. Redação e Exame de Qualificação (até 12 meses)", "", "", "", "X", "", "", "", ""],
        ["M6. Ajustes pós-qualificação e simulações completas (E1–E3)", "", "", "", "", "X", "X", "", ""],
        ["M7. Consolidação de resultados e submissão de artigo científico", "", "", "", "", "", "X", "X", ""],
        ["M8. Redação final, revisão e Defesa da Dissertação (até 24 meses)", "", "", "", "", "", "", "X", "X"],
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
                if r_idx in (5, 8):
                    set_cell_shading(cell, "EFF6FF")
                    run.bold = True
                elif val == "X":
                    run.bold = True

    # VII. REFERÊNCIAS (ABNT vigente — formato numérico na ordem de citação)
    add_section_heading(doc, "VII. REFERÊNCIAS")

    referencias = [
        "[1] SAFAYATULLAH, M. et al. A Comprehensive Review of Power Converter Topologies and Control Methods for Electric Vehicle Fast Charging Applications. IEEE Access, v. 10, p. 40753–40793, 2022. DOI: 10.1109/ACCESS.2022.3166935.",
        "[2] TIRUNAGARI, S.; GU, M.; MEEGAHAPOLA, L. Reaping the Benefits of Smart Electric Vehicle Charging and Vehicle-to-Grid Technologies: Regulatory, Policy and Technical Aspects. IEEE Access, v. 10, p. 114657–114672, 2022. DOI: 10.1109/ACCESS.2022.3217525.",
        "[3] BHATTACHARJEE, A. K.; KUTKUT, N. H.; BATARSEH, I. E. Review of Multiport Converters for Solar and Energy Storage Integration. IEEE Transactions on Power Electronics, v. 34, n. 2, p. 1431–1445, fev. 2019. DOI: 10.1109/TPEL.2018.2830788.",
        "[4] MEIKAP, S. et al. A Multi-Port Converter System for Grid Tied Electric Vehicle Charging Station. In: IEEE INTERNATIONAL SYMPOSIUM ON POWER ELECTRONICS FOR DISTRIBUTED GENERATION SYSTEMS (PEDG), 13., 2022, Kiel. Anais [...]. IEEE, 2022. p. 1–6. DOI: 10.1109/PEDG54999.2022.9923228.",
        "[5] INSTITUTE OF ELECTRICAL AND ELECTRONICS ENGINEERS. IEEE Std 519-2022: IEEE Standard for Harmonic Control in Electric Power Systems. New York: IEEE, 2022.",
        "[6] AGÊNCIA NACIONAL DE ENERGIA ELÉTRICA (ANEEL). Procedimentos de Distribuição de Energia Elétrica no Sistema Elétrico Nacional – PRODIST: Módulo 8 – Qualidade do Fornecimento de Energia Elétrica. Brasília, DF: ANEEL, revisão vigente.",
        "[7] VARZANEH, M. G. et al. A Single-Stage Multi-Port Buck-Boost Inverter. IEEE Transactions on Power Electronics, v. 36, n. 7, p. 7769–7782, jul. 2021. DOI: 10.1109/TPEL.2020.3042338.",
        "[8] KOUGIOULIS, I. et al. An Isolated Multiport DC–DC Converter for Integrated Electric Vehicle On-Board Charger. IEEE Journal of Emerging and Selected Topics in Power Electronics, v. 11, n. 4, p. 4178–4198, ago. 2023. DOI: 10.1109/JESTPE.2023.3276048.",
        "[9] LUKIANOV, M. O. et al. Scalable Multiport DC-DC Converter for Bidirectional EV Charging in DC Traction Grids. IEEE Transactions on Circuits and Systems II: Express Briefs, v. 72, n. 7, p. 968–972, jul. 2025. DOI: 10.1109/TCSII.2025.3572290.",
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

## DOCUMENTO OFICIAL (ANEXO III)

Consulte os arquivos formatados no padrão oficial do Edital (até 8 páginas, Arial 12, ABNT numérica):
- `Pre_Projeto_PPGESE_UFRPE_2027.docx`
- `Pre_Projeto_PPGESE_UFRPE_2027.pdf`

## VII. REFERÊNCIAS (ABNT — Formato Numérico)

""" + "\n\n".join(referencias) + "\n"

    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"[OK] Resumo Markdown salvo em: {MD_PATH}")


if __name__ == "__main__":
    build_document()
