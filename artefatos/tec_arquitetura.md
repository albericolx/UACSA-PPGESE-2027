# tec_arquitetura · Base Tecnológica e Arquitetura do Sistema — PPGESE/UFRPE (2027.1 Extra)

> Artefato 3 (Base Tecnológica, Topologia de Conversão e Estratégia de Controle Coordenado).
> Objetivo: especificar uma arquitetura **enxuta, reprodutível e tecnicamente rigorosa** de conversão fotovoltaica em barramento CC comum (3,3–7,4 kW) para recarga de veículos elétricos, alimentando diretamente as **Seções III (Objetivos) e IV (Metodologia)** do Anexo III.

---

## 1 · Visão Geral da Arquitetura Proposta (3 Portas em Barramento CC Comum)

Para eliminar a dupla conversão redundante (**CC → CA → CC**) presente nas estações convencionais em acoplamento CA — sem recorrer a topologias magneticamente excessivamente complexas —, adota-se uma arquitetura modular de **três portas acopladas a um Barramento CC Comum ($V_{dc} = 400\text{ V}$ nominal)**, dimensionada para escala residencial/institucional monofásica (**3,3 kW a 7,4 kW**, rede **220 Vrms / 60 Hz**):

```mermaid
flowchart LR
    PV["Arranjo Fotovoltaico (FV)<br/>200–300 V MPP"] -->|"Potência CC"| C1["Porta 1: Conversor CC–CC Boost<br/>(Unidirecional · MPPT IncCond)"]
    C1 <--> BUS(("Barramento CC Comum<br/>Vdc = 400 V"))
    BUS <--> C2["Porta 2: Conversor CC–CC Bidirecional<br/>(Half-Bridge Buck-Boost · CC/CV)"]
    C2 <--> EV["Bateria do Veículo Elétrico (VE)<br/>250–350 V · G2V / V2G"]
    BUS <--> C3["Porta 3: Inversor/Retificador Ponte Completa<br/>(Bidirecional + Filtro LCL)"]
    C3 <-->|"PCC: 220 Vrms / 60 Hz"| GRID["Rede de Distribuição BT<br/>(IEEE Std 519-2022 · PRODIST Mód. 8)"]

    CTRL["Supervisor de Controle Coordenado Multimodo<br/>(MPPT · Regulação Vdc · CC/CV · SOGI-PLL + PR)"] -.-> C1
    CTRL -.-> C2
    CTRL -.-> C3
```

### Por que esta topologia é inteligente e exequível em 24 meses?
- **Modularidade analítica:** Cada porta possui modelo matemático em espaço de estados bem estabelecido na literatura de Eletrônica de Potência, permitindo modelagem precisa (modelos médios para projeto de controladores e modelos chaveados para avaliação de perdas e THD).
- **Redução direta de perdas:** No caminho prioritário **FV → VE**, a energia permanece integralmente no domínio CC (passando apenas pelos estágios CC–CC), eliminando as perdas do inversor CC–CA e do retificador CA–CC do carregador convencional.
- **Baixa complexidade construtiva frente a topologias isoladas de múltiplos enrolamentos:** Mantém número enxuto de chaves semicondutoras e componentes magnéticos, facilitando o dimensionamento, a sintonia das malhas e a comparação justa (*apples-to-apples*) contra o *baseline* em acoplamento CA.

---

## 2 · Especificação dos Estágios de Potência e Malhas de Controle

| Estágio / Porta | Topologia de Potência | Estratégia de Controle | Variáveis Controladas / Meta |
| :--- | :--- | :--- | :--- |
| **Porta 1 (FV)** | Conversor CC–CC *Boost* unidirecional | **MPPT por Condutância Incremental (*IncCond*) adaptativo** + malha interna de corrente | Extração de máxima potência ($\eta_{MPPT} > 98\%$) sob variações rápidas de irradiância |
| **Porta 2 (VE)** | Conversor CC–CC Bidirecional *Half-Bridge* (*Buck-Boost*) | **Controle em cascata CC/CV** (corrente constante / tensão constante) com limites de SoC | Recarga segura da bateria (G2V) e descarga controlada (V2G opcional), baixo *ripple* de corrente |
| **Porta 3 (Rede BT)** | Inversor/Retificador Ponte Completa Monofásico + **Filtro LCL** | **SOGI-PLL** (sincronismo) + malha externa **PI** ($V_{dc}$) + malha interna **Proporcional-Ressonante (PR)** com compensação harmônica (3ª, 5ª e 7ª ordens) | Regulação de $V_{dc} = 400\text{ V}$, Fator de Potência $\ge 0{,}98$ e **$THD_i < 5\%$** no PCC (IEEE 519-2022 / PRODIST) |

---

## 3 · Estratégia de Controle Coordenado Multimodo

Uma camada supervisória determinística gerencia o balanço de potência instantâneo no barramento CC ($P_{FV} + P_{Rede} = P_{VE} + P_{Perdas}$), comutando suavemente entre **4 modos operacionais**:

| Modo | Condição Operacional | Fluxo de Potência | Função no Sistema |
| :---: | :--- | :--- | :--- |
| **Modo 1** | $P_{FV} \approx P_{VE}$ (sol pleno, VE conectado) | **FV → VE** (direto em CC) | Máxima eficiência global; interface de rede em *standby* ou compensação de perdas mínimas. |
| **Modo 2** | $P_{FV} < P_{VE}$ (nuvens ou período noturno) | **FV + Rede → VE** (G2V) | Rede complementa a recarga operando como retificador ativo com alto FP e baixa THD. |
| **Modo 3** | $P_{FV} > P_{VE}$ (excedente solar ou VE ausente/cheio) | **FV → VE + Rede** (ou FV → Rede) | Excedente fotovoltaico é injetado na rede de distribuição dentro dos limites IEEE 519 / PRODIST. |
| **Modo 4** | Horário de ponta / suporte à rede ($SoC > SoC_{min}$) | **VE → Rede** (V2G opcional) | Avaliação da capacidade de suporte bidirecional para alívio de demanda na rede BT. |

---

## 4 · Arquitetura *Baseline* para Comparação Científica (Acoplamento CA)

Para responder rigorosamente à Questão de Pesquisa, será modelada em paralelo uma **arquitetura de referência em acoplamento CA convencional** com a mesma potência nominal (3,3–7,4 kW) e mesmos parâmetros de perdas de chaves/filtros:
- **Inversor Fotovoltaico convencional** (Boost + Ponte Completa + Filtro LCL) injetando no barramento CA (220 Vrms / 60 Hz);
- **Carregador de VE convencional** (Retificador PFC CA–CC + Estágio CC–CC) absorvendo do barramento CA.

Essa comparação controlada isola de forma transparente o **ganho real de eficiência global ($\Delta\eta$)** e a **redução de estresse harmônico no PCC** obtidos pela arquitetura em barramento CC comum.

---

## 5 · Ferramentas Computacionais, Discretização e Lócus de Pesquisa

- **Ambiente Principal de Modelagem e Simulação:** **MATLAB/Simulink (com biblioteca Simscape Electrical)**, escolhido por integrar em uma única plataforma a modelagem de conversores chaveados e médios, módulos fotovoltaicos, baterias de íon-lítio, malhas de controle contínuas e discretas (domínio $z$), análise espectral FFT (*Powergui*) para verificação da norma IEEE Std 519-2022 e scripts de análise técnico-econômica. Como alternativa complementar (caso adotado pelo orientador/laboratório para modelagem térmica detalhada de semicondutores), a metodologia mantém plena compatibilidade com **PLECS** (incluindo *PLECS Blockset*) ou **PSIM**.
- **Avaliação de Discretização (Viabilidade Digital):** Após a validação no domínio contínuo, as malhas de controle (PI, PR e MPPT) serão discretizadas no domínio $z$ (método bilinear/Tustin) considerando frequências de amostragem e chaveamento típicas (ex.: $f_s = 10\text{–}20\text{ kHz}$), avaliando margens de estabilidade e preparando o algoritmo para eventual implementação futura em microcontroladores/DSPs.
- **Lócus de Pesquisa:** Laboratórios de pesquisa em Sistemas de Energia / Eletrônica de Potência da **Unidade Acadêmica do Cabo de Santo Agostinho (UACSA/UFRPE)**, articulados à **Linha L2 – Eficiência & Qualidade da Energia** do PPGESE.
