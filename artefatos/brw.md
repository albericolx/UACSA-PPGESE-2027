# brw · José Albérico Rocha da Silva — PPGESE/UFRPE (2027.1 Extra)

> Artefato 1 (Brainwriting Híbrido adaptado para Engenharia de Sistemas de Energia).
> Objetivo: estruturar o problema técnico-científico sem clichês, delimitar um recorte realista e exequível para 24 meses de Mestrado (qualificação em até 12 meses) e formular a Questão de Pesquisa para a **Linha L2 – Eficiência & Qualidade da Energia**.

---

## 1 · Onde atacar

### Gargalo Técnico-Energético (Crise)
- **Foco escolhido:** **Integração ineficiente entre geração fotovoltaica distribuída, recarga de veículos elétricos (VEs) e a rede elétrica de baixa tensão.**
- **Por que este problema é relevante:** A eletrificação crescente da frota veicular impõe picos de demanda e degradação da qualidade da energia elétrica (distorção harmônica de corrente – THD, quedas de tensão e desequilíbrios) nas redes de distribuição. Em paralelo, embora o Nordeste brasileiro (e Pernambuco em especial) apresente elevado potencial de irradiação solar, a integração convencional entre geração fotovoltaica (FV) e recarga de VEs geralmente ocorre por meio de múltiplos estágios independentes de conversão (CC → CA → CC), acumulando perdas energéticas, elevando custos de hardware e dificultando a coordenação entre a intermitência solar e a demanda de recarga.

### Tecnologias-Chave (A, B, C)
- **[A] Conversores Estáticos Multiporta / Bidirecionais em Barramento CC Comum:** Integração direta entre arranjo FV, bateria do VE e rede elétrica em um único barramento CC, reduzindo estágios de conversão redundantes e viabilizando fluxo controlado de potência (*Grid-to-Vehicle* – G2V e, opcionalmente, *Vehicle-to-Grid* – V2G).
- **[B] Estratégias de Controle Coordenado de Conversores de Potência:** Projeto e sintonia de malhas de controle (MPPT no estágio FV, regulação de tensão do barramento CC, controle CC/CV de recarga da bateria e sincronismo com a rede via PLL), com modelagem contínua e discretizada preparada para futura implementação em plataformas microcontroladas/DSP conforme diretriz do orientador.
- **[C] Otimização de Eficiência e Qualidade da Energia:** Combinação de algoritmos de rastreamento do ponto de máxima potência (MPPT) robustos a variações rápidas de irradiância com controle da interface de rede que assegure fator de potência próximo da unidade e baixa distorção harmônica total (THD em conformidade com IEEE 519 e PRODIST Módulo 8).

### Infraestruturas Energéticas (1, 2, 3)
- **[1] Microgeração Fotovoltaica Distribuída:** Arranjos FV sujeitos a variações dinâmicas de irradiância e temperatura (intermitência climática).
- **[2] Estação de Recarga de Veículos Elétricos (Nível 2 / CC):** Perfil de carga não linear e dinâmica de recarga em corrente constante / tensão constante (CC/CV) da bateria do VE.
- **[3] Rede Elétrica de Distribuição em Baixa Tensão:** Interface que exige conformidade rigorosa de qualidade da energia (THD, fator de potência e estabilidade de tensão).

---

## 2 · Clichês (o que evitar no pré-projeto)

| Clichê comum em propostas | O que acerta | Onde fica raso ou tecnicamente falho |
| :--- | :--- | :--- |
| "Conectar um inversor solar comercial à rede CA e ligar um carregador comum de VE na tomada" | Usa equipamentos prontos de mercado e dispensa desenvolvimento específico. | Impõe conversão redundante **CC → CA → CC**, acumulando perdas em múltiplos estágios completos e impedindo coordenação direta entre a geração FV e a recarga do VE. |
| "Usar apenas MPPT Perturbe & Observe (P&O) de passo fixo sem coordenação com o barramento CC" | Algoritmo simples e conhecido. | Gera oscilações em regime permanente, perda de eficiência sob variações bruscas de irradiância (nuvens rápidas) e flutuações no barramento CC que prejudicam a regulação da recarga. |
| "Avaliar o conversor apenas em regime permanente e irradiância constante" | Simplifica a modelagem inicial. | Não representa a operação real de sistemas fotovoltaicos nem as transições de modo (FV→VE, FV+Rede→VE, FV→Rede), deixando de testar a robustez dinâmica do controle. |
| "Focar apenas na recarga do veículo, ignorando a qualidade da energia na rede elétrica" | Atende à demanda imediata do usuário do VE. | Degrada a qualidade da energia da rede de distribuição (alta THD, baixo fator de potência e picos de demanda), violando limites normativos (IEEE 519 / PRODIST). |

---

## 3 · Matriz 3 × 3 de Alternativas e Seleção do Recorte

Cada célula apresenta uma proposta candidata (**Nome** · resumo técnico):

| | 1 · Microgeração FV | 2 · Recarga de VE (Bateria) | 3 · Rede de Distribuição BT |
| :--- | :--- | :--- | :--- |
| **A · Conversor Multiporta em Barramento CC** | **A1 · Estágio FV CC–CC** · Conversor elevador para extração solar com redução de ondulação (*ripple*) de corrente na entrada. | **A2 · Carregador Solar Direto CC–CC** · Acoplamento FV–VE em barramento CC eliminando a dupla conversão CC–CA–CC. | **A3 · Arquitetura Integrada FV–VE–Rede** · Barramento CC comum conectando estágio FV, conversor bidirecional do VE e inversor de interface com a rede. |
| **B · Controle Coordenado de Conversores** | **B1 · MPPT Adaptativo** · Estratégia de rastreamento de máxima potência com resposta rápida a variações de irradiância. | **B2 · Controlador CC/CV Coordenado** · Regulação dos modos de recarga e proteção elétrica da bateria acoplada ao barramento CC. | **B3 · Controle Hierárquico Multimodo** · Coordenação dos fluxos de potência entre FV, VE e rede elétrica em diferentes cenários de geração e demanda. |
| **C · Eficiência & Qualidade da Energia** | **C1 · Otimização de Rendimento FV** · Análise e redução de perdas nos estágios de conversão sob perfis reais de irradiância. | **C2 · Eficiência Global de Recarga** · Comparação quantitativa de perdas entre acoplamento CC comum e acoplamento CA convencional. | **C3 · Mitigação de THD e Alto FP** · Controle da interface CC–CA garantindo conformidade com IEEE 519 / PRODIST Módulo 8 e suporte bidirecional G2V/V2G. |

### Mapa Impacto Científico × Viabilidade em 24 Meses (Mestrado Acadêmico)

| | Viabilidade Alta (24 meses) | Viabilidade Baixa / Risco Alto |
| :--- | :--- | :--- |
| **Impacto Alto** | **A3** (Arquitetura FV–VE–Rede em barramento CC), **B3** (Controle coordenado multimodo), **C3** (Eficiência + Qualidade de Energia: THD e FP) | Construção de carregador rápido comercial de alta potência ($\ge 50\text{ kW}$) ou desenvolvimento de hardware embarcado complexo sem bancada dedicada prévia |
| **Impacto Moderado** | **A2** (Carregador solar isolado sem rede), **B1** (Apenas MPPT isolado), **B2** (Apenas CC/CV isolado) | **A1** (Estágio FV sem integração com VE), **C1** (Apenas perdas FV sem análise de qualidade na rede) |

### Teste de Rigor Científico (Sustentabilidade da Proposta)

| Proposta Combinada | Ganho técnico mensurável | Por que uma solução convencional não resolve? | Se sustenta? |
| :--- | :--- | :--- | :--- |
| **A3 + B3 + C3 (Proposta Integrada)** | Elevação da eficiência global da recarga FV (eliminação da dupla conversão CC–CA–CC), manutenção da THD de corrente na rede abaixo de 5% (IEEE 519), fator de potência próximo da unidade e estabilidade do barramento CC sob transitórios. | Sistemas convencionais operam com conversores desacoplados no lado CA, sofrem maiores perdas de conversão e não coordenam dinamicamente a intermitência solar com a demanda do VE e a qualidade da energia da rede. | **SIM — núcleo sólido, realista e 100% aderente à Linha L2.** |
| Apenas A2 (Carregador FV isolado *off-grid*) | Alta eficiência CC–CC direta. | Depende totalmente da disponibilidade solar; sem interface com a rede, não garante recarga contínua nem aborda os indicadores de qualidade da energia na rede elétrica. | **NÃO (incompleto para L2).** |
| Apenas B1 (MPPT isolado) | Melhoria pontual de extração no painel. | Tema já amplamente consolidado quando tratado isoladamente, sem a coordenação de fluxo de potência com VE e rede. | **NÃO (baixa originalidade isolada).** |

---

## 4 · Motores de Refinamento (Ajuste de Escopo com Prudência e Rigor)

| Motor | Decisão de Engenharia | O que mudou na proposta |
| :--- | :--- | :--- |
| **Juntar** | Integrar **A3 + B3 + C3** em um sistema unificado de três portas (FV + Bateria do VE + Rede Elétrica) sobre barramento CC comum. | O projeto ataca simultaneamente os dois pilares da **Linha L2**: **Eficiência Energética** (redução de estágios de conversão) e **Qualidade da Energia** (THD e fator de potência na rede). |
| **Reescalar (Prudência e Inteligência Técnica)** | Ancorar a validação em **modelagem matemática rigorosa, simulação computacional detalhada** (em ambiente de eletrônica de potência definido junto ao orientador, como MATLAB/Simulink, PSIM ou PLECS) e **análise técnico-econômica de eficiência energética**, mantendo o escopo enxuto, inteligente e 100% exequível em 24 meses (com eventual discretização/prototipagem de controle como etapa complementar condicionada à infraestrutura do laboratório da UACSA). | Alinha perfeitamente o projeto ao perfil real do candidato (**Engenheiro Eletricista pela UFCG** com formação complementar em **Administração pela UFPB**), unindo rigor elétrico-energético a uma visão clara de viabilidade e exequibilidade nos prazos do PPGESE (qualificação em 12 meses; defesa em 24 meses). |
| **Restringir** | Delimitar o estudo a uma **estação de recarga de baixa potência (escala residencial/institucional, ex.: 3,3 kW a 7,4 kW)**, operando em modos bem definidos (FV→VE, FV+Rede→VE, FV→Rede e opcionalmente VE→Rede/V2G). | Mantém a complexidade controlada e foca o esforço científico na modelagem, na coordenação das malhas de controle e na análise quantitativa comparativa de eficiência e qualidade da energia. |

---

## 5 · O que fica, o que sai e Questão de Pesquisa

### O que FICA no escopo
1. Modelagem matemática (espaço de estados / modelos médios e chaveados) de uma arquitetura de conversão de potência em barramento CC comum integrando geração fotovoltaica, bateria de VE e rede elétrica de baixa tensão.
2. Projeto e sintonia de uma estratégia de controle coordenado multimodo (MPPT no estágio FV, controle CC/CV bidirecional no estágio do VE e controle de barramento CC + corrente senoidal com baixo THD e alto fator de potência na interface com a rede), incluindo sua discretização para análise de viabilidade em plataformas digitais (microcontroladores/DSPs).
3. Simulação computacional abrangente (em ferramenta definida com o orientador) sob cenários dinâmicos de variação de irradiância, perfis de carga do VE e distúrbios na rede.
4. Análise comparativa quantitativa de desempenho (eficiência global $\eta$, THD, fator de potência e resposta transitória) frente à arquitetura convencional em acoplamento CA (dupla conversão).

### O que SAI do escopo (deliberação explícita)
- Construção de eletroposto comercial de alta potência em escala real ou certificação comercial junto a concessionárias.
- Desenvolvimento de firmware embarcado industrial de alta complexidade como requisito obrigatório para a defesa (a implementação prática/bancada em escala reduzida poderá ser avaliada como etapa complementar, conforme infraestrutura laboratorial e orientação).
- Modelagem eletroquímica detalhada de degradação interna de células de lítio (utiliza-se modelo elétrico equivalente consolidado na literatura).
- Aplicativos móveis, sistemas de faturamento ou plataformas em nuvem.

### Título Provisório (Sujeito a Refinamento após Mapeamento de Gaps na Fase 2 — `cmp.md`)
> **Modelagem e Estratégia de Controle de um Sistema de Conversão Fotovoltaico em Barramento CC Comum para Recarga de Veículos Elétricos com Foco em Eficiência e Qualidade da Energia**

### Questão de Pesquisa Preliminar (A ser Calibrada pelos Gaps Auditados em `cmp.md`)
> *"Em que medida uma arquitetura de conversão multiporta em barramento CC comum, associada a uma estratégia de controle coordenado dos estágios de potência, é capaz de elevar a eficiência global da recarga fotovoltaica de veículos elétricos e manter os indicadores de qualidade da energia na interface com a rede elétrica dentro dos limites normativos (IEEE 519 e PRODIST Módulo 8), sob condições dinâmicas de variação de irradiância e demanda de carga, em comparação à arquitetura convencional de acoplamento CA?"*

> **Nota Metodológica:** Conforme a estratégia iterativa do projeto, tanto o título definitivo quanto a questão de pesquisa e os objetivos serão consolidados após a auditoria do estado da arte e identificação objetiva das lacunas (*gaps*) na Fase 2 (`artefatos/cmp.md`), garantindo uma proposta enxuta, inovadora, coerente com a Linha L2 e plenamente exequível em 24 meses.
