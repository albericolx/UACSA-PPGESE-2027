# exp · Protocolo de Simulação, Métricas, Resultados e Cronograma — PPGESE/UFRPE (2027.1 Extra)

> Artefato 4 (Desenho Experimental, Indicadores de Desempenho, Impactos e Cronograma de 24 Meses).
> Objetivo: estruturar uma validação **quantitativa, falseável e exequível** no ambiente **MATLAB/Simulink (Simscape Electrical)**, alimentando diretamente as **Seções IV (Análise de dados), V (Resultados Esperados) e VI (Cronograma)** do Anexo III.

---

## 1 · Protocolo de Simulação e Validação (4 Experimentos Estruturados)

A pesquisa adota **abordagem quantitativa**, combinando pesquisa bibliográfica, modelagem analítica e **simulação computacional comparativa** em **MATLAB/Simulink (Simscape Electrical)**, executada nos laboratórios da **UACSA/UFRPE**. Todos os cenários comparam a **Arquitetura Proposta (Barramento CC Comum)** contra a **Arquitetura *Baseline* (Acoplamento CA Convencional)** sob idêntica potência nominal (3,3–7,4 kW) e parâmetros equivalentes de semicondutores e filtros.

### E1 · Regime Permanente e Eficiência Global (Barramento CC vs. Acoplamento CA)
- **Objetivo:** Quantificar o ganho real de eficiência energética ($\Delta\eta$) obtido pela eliminação da dupla conversão CC→CA→CC.
- **Cenários testados:** Operação nos Modos 1 (FV→VE), 2 (FV+Rede→VE) e 3 (FV→VE+Rede) em diferentes níveis de carregamento (25%, 50%, 75% e 100% da potência nominal).
- **Saídas:** Curvas de eficiência global ($\eta_{global}$) e decomposição de perdas (condução e chaveamento) comparando acoplamento CC comum vs. acoplamento CA.

### E2 · Resposta Dinâmica sob Perfis de Irradiância do Nordeste Brasileiro
- **Objetivo:** Avaliar a robustez das malhas de controle (MPPT *IncCond* adaptativo, regulação de $V_{dc}$ e transição suave entre modos) frente à intermitência solar real.
- **Cenários testados:**
  1. Degraus e rampas bruscas de irradiância ($1000 \rightarrow 400 \rightarrow 800\text{ W/m}^2$, $T = 25\text{–}45\text{ }^\circ\text{C}$), simulando passagem rápida de nuvens;
  2. Perfis diários típicos de irradiância da Região Metropolitana do Recife / Zona da Mata de Pernambuco (dados públicos de referência solarimétrica, como INPE/CRESESB).
- **Saídas:** Eficiência de rastreamento MPPT ($\eta_{MPPT}$), desvio máximo/sobressinal de $V_{dc}$ ($\Delta V_{dc,\max}$) e tempo de acomodação ($t_s$) nas transições entre Modos 1, 2 e 3.

### E3 · Qualidade da Energia no PCC (IEEE Std 519-2022 e PRODIST Módulo 8)
- **Objetivo:** Verificar se a interface bidirecional com a rede (Ponte Completa + Filtro LCL + SOGI-PLL + Controle PR com compensação harmônica) mantém a distorção harmônica e o fator de potência dentro dos padrões normativos.
- **Cenários testados:**
  1. Rede senoidal ideal sob modos G2V (recarga), injeção FV→Rede e suporte V2G;
  2. Rede de distribuição BT com distorção prévia de tensão (3ª e 5ª harmônicas, simulando condição realista de rede fraca/poluída).
- **Saídas:** Análise espectral por FFT (*Powergui*) da corrente no PCC ($THD_i$ / $TDD$ conforme **IEEE Std 519-2022**), distorção de tensão ($THD_v$ conforme **ANEEL PRODIST Módulo 8**) e Fator de Potência (FP).

### E4 · Discretização das Malhas e Análise Técnico-Econômica Integrada
- **Objetivo:** Avaliar a viabilidade prática sob duas frentes complementares:
  1. **Discretização Digital:** Conversão das malhas contínuas (PI, PR e MPPT) para o domínio discreto $z$ (método de Tustin, $f_s = 10\text{–}20\text{ kHz}$), verificando preservação de estabilidade, THD e resposta transitória para futura implementação em DSP/microcontrolador;
  2. **Avaliação Técnico-Econômica:** Projeção anual da energia poupada (kWh/ano) pela redução de perdas em relação ao acoplamento CA, estimativa de emissões evitadas ($\text{kg CO}_2/\text{ano}$) e indicadores de viabilidade econômica aplicados ao contexto tarifário de Pernambuco.

---

## 2 · Tabela de Métricas Quantitativas e Critérios de Validação (Falseabilidade)

| Indicador / Métrica | Meta / Critério de Conformidade | Referência Normativa / Científica | Condição de Refutação (Risco Honesto) |
| :--- | :--- | :--- | :--- |
| **Eficiência Global ($\eta_{global}$)** | Ganho positivo ($\Delta\eta \ge 2\text{–}4$ p.p.) no Modo 1 (FV→VE) frente ao *baseline* CA | Benchmark interno + literatura IEEE | Se $\Delta\eta < 1$ p.p., o benefício energético da arquitetura CC não justifica a troca do acoplamento CA. |
| **Eficiência de MPPT ($\eta_{MPPT}$)** | $\ge 98\%$ em regime permanente e rastreamento estável em rampas de nuvens | Literatura de Eletrônica de Potência | Oscilações persistentes ou perda de ponto de máxima potência sob variações rápidas de irradiância. |
| **Regulação do Barramento CC ($\Delta V_{dc}$)** | Desvio transitório $\le \pm 5\%$ de $400\text{ V}$ com $t_s < 100\text{ ms}$ | Boas práticas de controle de conversores | Instabilidade ou sobressinal excessivo na comutação entre Modos 1, 2 e 3. |
| **Distorção Harmônica de Corrente ($THD_i$)** | $< 5\%$ no PCC (em regime nominal) | **IEEE Std 519-2022** | Violação do limite de 5% mesmo sob compensação harmônica PR + filtro LCL. |
| **Distorção de Tensão ($THD_v$) e Fator de Potência** | $THD_v$ conforme limites de BT; $FP \ge 0{,}98$ | **ANEEL PRODIST Módulo 8** | Degradação do FP ou amplificação de ressonância do filtro LCL em rede distorcida. |
| **Desempenho Discretizado (Domínio $z$)** | Variação $< 1\%$ em $\eta$ e manutenção de $THD_i < 5\%$ frente ao modelo contínuo | Projeto de controle digital | Perda de margem de fase/estabilidade na taxa de amostragem de $10\text{–}20\text{ kHz}$. |

---

## 3 · Resultados Esperados e Produtos Acadêmicos (Seção V do Anexo III)

### Benefícios e Impactos Esperados (5 Dimensões Exigidas pelo Edital)
- **Científico:** Modelagem aberta e validada de uma arquitetura multiporta em barramento CC comum de baixa potência com controle coordenado multimodo, preenchendo a lacuna entre o projeto dinâmico do conversor e a conformidade combinada com IEEE Std 519-2022 e PRODIST Módulo 8.
- **Acadêmico:** Fortalecimento da **Linha L2 (Eficiência & Qualidade da Energia)** do PPGESE/UACSA, gerando modelos computacionais reprodutíveis em MATLAB/Simulink que podem servir de base para futuros TCCs, iniciações científicas e validações experimentais em bancada no programa.
- **Econômico:** Redução de perdas energéticas na recarga solar de VEs e demonstração de indicadores de viabilidade técnico-econômica para instalações residenciais, condominiais e institucionais.
- **Ambiental:** Ampliação do aproveitamento direto de energia solar limpa para mobilidade elétrica, reduzindo perdas elétricas e emissões indiretas de gases de efeito estufa ($\text{CO}_2$).
- **Social:** Contribuição para a democratização de soluções eficientes e acessíveis de recarga fotovoltaica de veículos elétricos em regiões de alta irradiação solar como Pernambuco e o Nordeste brasileiro, mitigando impactos na rede pública de distribuição.

### Produtos Acadêmicos Previstos
1. **Dissertação de Mestrado** defendida no PPGESE-UFRPE (até o 24º mês).
2. **1 trabalho completo em anais de congresso nacional ou internacional** da área de Engenharia Elétrica / Eletrônica de Potência (ex.: *COBEP – Congresso Brasileiro de Eletrônica de Potência* ou *CBA – Congresso Brasileiro de Automática*), previsto a partir da qualificação.
3. **1 artigo científico submetido a periódico indexado (Qualis A1–B2 em Engenharias IV)** (ex.: *IEEE Access*, *Energies* ou *Revista Eletrônica de Potência – SOBRAEP*), consolidando os resultados finais da dissertação.
4. **Repositório aberto de modelos e scripts de simulação (MATLAB/Simulink)** documentados para reprodutibilidade científica no PPGESE/UACSA.

---

## 4 · Cronograma de Execução em Tabela (Seção VI do Anexo III — 24 Meses)

> Respeita rigorosamente os prazos obrigatórios do Edital: **(i) Qualificação em até 12 meses** e **(ii) Defesa do Mestrado em até 24 meses**.

| Meta / Etapa do Projeto | T1 (M1–3) | T2 (M4–6) | T3 (M7–9) | T4 (M10–12) | T5 (M13–15) | T6 (M16–18) | T7 (M19–21) | T8 (M22–24) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **M1.** Créditos em disciplinas do PPGESE e revisão sistemática da literatura | X | X | X | | | | | |
| **M2.** Capacitação em MATLAB/Simulink (Simscape Electrical) e definição de parâmetros | X | X | | | | | | |
| **M3.** Modelagem matemática e simulação dos conversores (Barramento CC e *Baseline* CA) | | X | X | | | | | |
| **M4.** Projeto e sintonia do controle coordenado multimodo (MPPT, CC/CV, SOGI-PLL + PR) | | | X | X | | | | |
| **M5.** Redação do texto e **Exame de Qualificação (até 12 meses)** | | | | **X** | | | | |
| **M6.** Simulações dinâmicas completas (E1–E3: Nordeste, IEEE 519-2022 e PRODIST Mód. 8) | | | | | X | X | | |
| **M7.** Discretização das malhas (domínio $z$) e análise técnico-econômica (E4) | | | | | | X | X | |
| **M8.** Submissão de artigos científicos (congresso e periódico Qualis A1–B2) | | | | | X | | X | X |
| **M9.** Redação final, revisão e **Defesa da Dissertação de Mestrado (até 24 meses)** | | | | | | | X | **X** |
