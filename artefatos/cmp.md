# cmp · Competidores, Estado da Arte e Contribuição — PPGESE/UFRPE (2027.1 Extra)

> Artefato 2 (Competidores, Literatura Auditada e Lacuna Científica).
> Objetivo: mapear soluções comerciais e artigos científicos revisados por pares (IEEE / Qualis A1–A2 em Engenharias IV, com DOI verificado), construir a matriz comparativa de *gaps* e consolidar a **contribuição original**, calibrando definitivamente o título, a questão de pesquisa e os objetivos do pré-projeto na **Linha L2 – Eficiência & Qualidade da Energia**.

---

## 1 · Catálogo de Referências Auditadas (Estado da Arte)

### A. Soluções Comerciais de Referência (Indústria)
1. **Huawei FusionCharge + FusionSolar (DC-Coupled Power Pooling):** Arquitetura comercial de alta potência (até 480 kW+) baseada em barramento CC comum com refrigeração líquida, integrando geração FV, armazenamento estacionário (BESS) e dispensadores de recarga ultrarrápida.
2. **SolarEdge DC-Coupled EV Charging (Ecossistema SolarEdge ONE):** Integração em acoplamento CC orientada por otimizadores proprietários de módulo (MLPE) e gestão por software proprietário para instalações residenciais/comerciais leves (até 24 kW).
3. **Fronius Symo + Wattpilot (Acoplamento CA Inteligente):** Solução amplamente difundida em baixa potência (residencial/institucional) que coordena o excedente fotovoltaico para recarga de VEs via barramento CA (exigindo conversão CC→CA no inversor FV e nova conversão CA→CC no carregador).

### B. Artigos Científicos Revisados por Pares (IEEE — DOIs Verificados)
1. **Bhattacharjee, A. K.; Kutkut, N. H.; Batarseh, I. E. (2019).** *Review of Multiport Converters for Solar and Energy Storage Integration.* **IEEE Transactions on Power Electronics**, v. 34, n. 2, p. 1431–1445. DOI: `10.1109/TPEL.2018.2830788`.
   - *Contribuição:* Taxonomia de conversores multiporta (isolados e não isolados) integrando FV, armazenamento e barramento CC para redução de estágios de conversão.
2. **Varzaneh, M. G. et al. (2021).** *A Single-Stage Multi-Port Buck-Boost Inverter.* **IEEE Transactions on Power Electronics**, v. 36, n. 7, p. 7769–7782. DOI: `10.1109/TPEL.2020.3042338`.
   - *Contribuição:* Topologias multiporta compartilhando barramento/rede de impedância para reduzir contagem de componentes entre FV, armazenamento e rede.
3. **Safayatullah, M. et al. (2022).** *A Comprehensive Review of Power Converter Topologies and Control Methods for Electric Vehicle Fast Charging Applications.* **IEEE Access**, v. 10, p. 40753–40793. DOI: `10.1109/ACCESS.2022.3166935`.
   - *Contribuição:* Revisão abrangente de topologias de recarga de VEs, arquiteturas multiporta e estratégias de controle bidirecional conectadas à rede.
4. **Tirunagari, S.; Gu, M.; Meegahapola, L. (2022).** *Reaping the Benefits of Smart Electric Vehicle Charging and Vehicle-to-Grid Technologies: Regulatory, Policy and Technical Aspects.* **IEEE Access**, v. 10, p. 114657–114672. DOI: `10.1109/ACCESS.2022.3217525`.
   - *Contribuição:* Estruturas de gestão energética integrando recarga inteligente de VEs, V2G e geração renovável com barramento CC flexível.
5. **Meikap, S.; Das, D.; Kumar, C.; Buticchi, G. (2022).** *A Multi-Port Converter System for Grid Tied Electric Vehicle Charging Station.* **IEEE PEDG 2022**. DOI: `10.1109/pedg54999.2022.9923228`.
   - *Contribuição:* Sistema conversor multiporta isolado conectando geração FV, armazenamento, VE e rede elétrica.
6. **Kougioulis, I.; Pal, A.; Wheeler, P.; Ahmed, M. R. (2023).** *An Isolated Multiport DC–DC Converter for Integrated Electric Vehicle On-Board Charger.* **IEEE Journal of Emerging and Selected Topics in Power Electronics**, v. 11, n. 4, p. 4178–4198. DOI: `10.1109/JESTPE.2023.3276048`.
   - *Contribuição:* Conversor CC–CC multiporta isolado de alta eficiência projetado para carregador embarcado (*on-board*) em VEs.
7. **Abuelrub, A.; Hamed, F.; Hedel, J.; Al-Masri, H. M. (2023).** *Feasibility Study for Electric Vehicle Usage in a Microgrid Integrated with Renewable Energy.* **IEEE Transactions on Transportation Electrification**, v. 9, n. 3, p. 4306–4315. DOI: `10.1109/TTE.2023.3243237`.
   - *Contribuição:* Estudo de viabilidade técnica e compatibilidade com a rede para integração de VEs e geração solar FV em microrredes.
8. **Lukianov, M. O. et al. (2025).** *Scalable Multiport DC-DC Converter for Bidirectional EV Charging in DC Traction Grids.* **IEEE Transactions on Circuits and Systems II: Express Briefs**, v. 72, p. 968–972. DOI: `10.1109/TCSII.2025.3572290`.
   - *Contribuição:* Conversor CC–CC multiporta escalável para recarga bidirecional de VEs em redes de tração CC.

### C. Referências Normativas Obrigatórias (Qualidade da Energia)
9. **IEEE Std 519-2022.** *IEEE Standard for Harmonic Control in Electric Power Systems.* Institute of Electrical and Electronics Engineers, 2022. (Define limites de distorção harmônica de corrente/TDD e tensão no PCC, atualizados para recursos baseados em inversores — IBRs).
10. **ANEEL — PRODIST Módulo 8.** *Procedimentos de Distribuição de Energia Elétrica no Sistema Elétrico Nacional: Qualidade do Fornecimento de Energia Elétrica.* Agência Nacional de Energia Elétrica, revisão vigente. (Regulamentação brasileira de qualidade de tensão, limites de distorção harmônica e conformidade em redes de distribuição).

---

## 2 · Matriz Comparativa dos 3 + 3 Mais Próximos (Análise de *Gaps*)

Eixos de avaliação alinhados à **Linha L2 (Eficiência & Qualidade da Energia)** do PPGESE-UFRPE:
- **E1:** Barramento CC comum (evita dupla conversão CC→CA→CC entre FV e VE)
- **E2:** Adequado à baixa potência residencial/institucional (3,3–7,4 kW) com topologia enxuta/aberta
- **E3:** Controle coordenado multimodo (FV→VE, FV+Rede→VE, FV→Rede / G2V-V2G)
- **E4:** Modelagem dinâmica detalhada de conversores e malhas de controle (transitórios de irradiância e carga)
- **E5:** Verificação conjunta de Qualidade da Energia no PCC sob **IEEE 519-2022 e PRODIST Módulo 8**
- **E6:** Benchmark quantitativo direto contra acoplamento CA convencional (eficiência global $\eta$ e perdas)
- **E7:** Avaliação com perfis realistas de irradiância do Nordeste brasileiro + análise técnico-econômica de viabilidade

| Referência (3 Comerciais + 3 Artigos Mais Próximos) | E1 (Barr. CC) | E2 (Baixa Pot. / Aberta) | E3 (Multimodo) | E4 (Dinâmica Conv.) | E5 (IEEE 519 + PRODIST) | E6 (Bench. vs. CA) | E7 (Nordeste + Téc.-Econ.) | Principal Limitação (*Gap*) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1. Huawei FusionCharge + FusionSolar** *(Comercial)* | ✔ | ✘ | ✔ | ✘ | ✘ | ✘ | ✘ | Arquitetura proprietária fechada e de altíssima potência (480 kW+), inviável para estudo aberto em baixa potência. |
| **2. SolarEdge DC-Coupled** *(Comercial)* | ✔ | ✘ | ✔ | ✘ | ✘ | ✘ | ✘ | Ecossistema fechado dependente de MLPE proprietário; sem acesso a malhas de controle nem validação PRODIST. |
| **3. Fronius Symo + Wattpilot** *(Comercial)* | ✘ | ✔ | ◑ | ✘ | ◑ | ✘ | ✘ | Opera em acoplamento CA, sofrendo perdas por dupla conversão CC→CA→CC entre geração solar e bateria do VE. |
| **4. Meikap et al. (IEEE PEDG, 2022)** *(Artigo)* | ✔ | ◑ | ✔ | ✔ | ✘ | ✘ | ✘ | Topologia isolada magneticamente mais complexa; não valida normas brasileiras (PRODIST) nem compara perdas vs. CA em cenário regional. |
| **5. Kougioulis et al. (IEEE JESTPE, 2023)** *(Artigo)* | ✔ | ◑ | ◑ | ✔ | ✘ | ✘ | ✘ | Focado em carregador embarcado (*on-board*) no veículo; não trata interface de estação de recarga com rede BT (THD/FP no PCC). |
| **6. Abuelrub et al. (IEEE TTE, 2023)** *(Artigo)* | ◑ | ✔ | ✔ | ✘ | ✘ | ◑ | ✘ | Análise em nível macro de microrrede; não modela dinâmica dos conversores de potência nem mitigação harmônica em transitórios rápidos. |
| **Nossa Proposta (PPGESE-UFRPE 2027)** | **✔** | **✔** | **✔** | **✔** | **✔** | **✔** | **✔** | **Integra modelagem dinâmica de conversores em barramento CC comum (3,3–7,4 kW), controle coordenado, conformidade IEEE 519/PRODIST e comparação técnico-econômica vs. acoplamento CA.** |

*(Legenda: `✔` Atende plenamente · `◑` Atende parcialmente · `✘` Não atende / lacuna aberta).*

---

## 3 · Síntese dos 3 *Gaps* que Sustentam a Inovação

1. **Gap Arquitetural em Baixa Potência:** Soluções acessíveis de baixa potência ainda predominam em acoplamento CA (dupla conversão), enquanto soluções CC-acopladas comerciais são fechadas e proprietárias. Há espaço para uma arquitetura **enxuta, aberta e reprodutível** em barramento CC comum voltada à escala residencial/institucional (3,3–7,4 kW).
2. **Gap entre Nível de Conversor e Conformidade Regulatória Brasileira:** Trabalhos de eletrônica de potência raramente avaliam simultaneamente o desempenho dinâmico do conversor multiporta sob transitórios rápidos e a conformidade combinada com **IEEE Std 519-2022** (corrente/TDD no PCC) e **PRODIST Módulo 8** (tensão/QEE no Brasil), enquanto estudos de microrrede costumam omitir a dinâmica real dos conversores.
3. **Gap de Avaliação Técnico-Econômica Integrada ao Contexto Solar do Nordeste:** Faltam benchmarks quantitativos diretos que comparem **acoplamento CC comum vs. acoplamento CA convencional** considerando tanto métricas elétricas (eficiência global $\eta$, THD, fator de potência) quanto **indicadores técnico-econômicos de aproveitamento energético** sob perfis de irradiância típicos de Pernambuco/Nordeste.

---

## 4 · Frase Canônica da Contribuição e Calibração Final do Escopo

### Frase Canônica da Contribuição
> *"Diferentemente de sistemas comerciais proprietários ou em acoplamento CA (que acumulam perdas de dupla conversão) e de estudos acadêmicos que tratam isoladamente o conversor ou o planejamento macro da rede, esta pesquisa propõe uma modelagem integrada e uma estratégia de controle coordenado multimodo para uma arquitetura de conversão fotovoltaica em barramento CC comum de baixa potência (3,3–7,4 kW), validando simultaneamente o ganho de eficiência global frente ao acoplamento CA, a conformidade de qualidade da energia no PCC segundo IEEE Std 519-2022 e PRODIST Módulo 8, e a viabilidade técnico-econômica sob perfis dinâmicos de irradiância do Nordeste brasileiro."*

### Título Calibrado pelos *Gaps* (Pronto para o Anexo III)
> **Modelagem, Controle Coordenado e Análise Técnico-Energética de um Sistema de Conversão Fotovoltaico em Barramento CC Comum para Recarga de Veículos Elétricos com Foco em Eficiência e Qualidade da Energia**

### Questão de Pesquisa Calibrada (Seção I do Anexo III)
> *"Em que medida uma arquitetura de conversão fotovoltaica em barramento CC comum de baixa potência (3,3–7,4 kW), operada por uma estratégia de controle coordenado multimodo, supera a arquitetura convencional de acoplamento CA em eficiência global de recarga de veículos elétricos e viabilidade técnico-energética, mantendo os indicadores de qualidade da energia no ponto de acoplamento comum dentro dos limites da norma IEEE Std 519-2022 e do PRODIST Módulo 8 sob variações dinâmicas de irradiância e demanda?"*

### Objetivo Geral e Específicos Calibrados (Seção III do Anexo III — Revisados com Prudência)
- **Objetivo Geral:** Modelar, projetar a estratégia de controle coordenado e avaliar, sob os aspectos de eficiência energética e qualidade da energia, um sistema de conversão fotovoltaico em barramento CC comum de baixa potência (3,3–7,4 kW) para recarga de veículos elétricos conectado à rede de distribuição, comparando seu desempenho ao da arquitetura convencional de acoplamento CA.
- **Objetivos Específicos (4 metas exequíveis em 24 meses):**
  1. Realizar revisão sistemática da literatura sobre conversores multiporta em barramento CC comum, estratégias de controle para integração FV–VE–Rede e requisitos normativos (IEEE Std 519-2022 e PRODIST Módulo 8).
  2. Desenvolver a modelagem matemática e computacional dos estágios de potência integrados em barramento CC comum de 400 V (conversor CC–CC Boost fotovoltaico, conversor CC–CC Buck-Boost para a bateria do VE e inversor/retificador ponte completa com filtro LCL), bem como do modelo *baseline* em acoplamento CA.
  3. Projetar e sintonizar a estratégia de controle coordenado para os três modos operacionais fundamentais (FV→VE, FV+Rede→VE e FV→VE+Rede), contemplando MPPT, controle CC/CV, sincronismo PLL, regulação do barramento CC e controle de corrente na interface com a rede.
  4. Simular e comparar quantitativamente o desempenho dinâmico e em regime permanente das arquiteturas CC e CA sob perfis de irradiância característicos de Pernambuco, avaliando ganhos de eficiência global, conformidade harmônica no PCC (IEEE Std 519-2022 e PRODIST Módulo 8) e estimativa simplificada de energia poupada.
