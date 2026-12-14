# brw · José Albérico Rocha da Silva — PPGESE/UFRPE (2027.1 Extra)

> Artefato 1 (Brainwriting Híbrido adaptado para Engenharia de Sistemas de Energia).
> Objetivo: estruturar o problema técnico-científico sem clichês, delimitar um recorte exequível para 24 meses de Mestrado (qualificação em até 12 meses) e formular a Questão de Pesquisa para a **Linha L2 – Eficiência & Qualidade da Energia**.

---

## 1 · Onde atacar

### Gargalo Técnico-Energético (Crise)
- **Foco escolhido:** **Integração ineficiente entre geração fotovoltaica distribuída, recarga de veículos elétricos (VEs) e a rede elétrica de baixa tensão.**
- **Por que este problema é relevante:** A eletrificação acelerada da frota veicular impõe picos de demanda e degradação da qualidade da energia elétrica (distorção harmônica de corrente – THD, quedas de tensão e desequilíbrios) nas redes de distribuição. Em paralelo, embora o Nordeste brasileiro (e Pernambuco em especial) apresente elevado potencial de irradiação solar, a integração convencional entre geração fotovoltaica (FV) e recarga de VEs geralmente ocorre via múltiplos estágios independentes de conversão (CC → CA → CC), acumulando perdas energéticas, elevando custos de hardware e subaproveitando estratégias de controle digital coordenado.

### Tecnologias-Chave (A, B, C)
- **[A] Conversores Estáticos Multiporta / Bidirecionais em Barramento CC Comum:** Integração direta entre módulo FV, bateria do VE e rede elétrica em um único barramento CC, reduzindo estágios de conversão redundantes e viabilizando fluxo bidirecional (*Grid-to-Vehicle* – G2V e *Vehicle-to-Grid* – V2G).
- **[B] Controle Digital Embarcado em Microcontroladores/DSPs:** Implementação discreta de malhas de controle (MPPT, regulação do barramento CC, controle de corrente/tensão de carga e sincronismo com a rede via PLL), aproveitando a formação do candidato em Computação e experiência prática em Sistemas Embarcados (ESP32), com abertura para plataformas DSP de laboratório (ex.: TI C2000 ou STM32) conforme diretriz do orientador.
- **[C] Controle Coordenado de Eficiência e Qualidade da Energia:** Algoritmos de rastreamento do ponto de máxima potência (MPPT) robustos a variações rápidas de irradiância combinados ao controle de injeção/absorção na rede com fator de potência próximo da unidade e baixa distorção harmônica total (THD em conformidade com IEEE 519 e PRODIST Módulo 8).

### Infraestruturas Energéticas (1, 2, 3)
- **[1] Microgeração Fotovoltaica Distribuída:** Arranjos FV sujeitos a variações rápidas de irradiância e temperatura (intermitência climática).
- **[2] Estação de Recarga de Veículos Elétricos (Nível 2 / CC):** Perfil de carga não linear e dinâmica de recarga em corrente constante / tensão constante (CC/CV) da bateria do VE.
- **[3] Rede Elétrica de Distribuição em Baixa Tensão:** Interface que exige conformidade rigorosa de qualidade da energia (THD, fator de potência e estabilidade de tensão).

---

## 2 · Clichês (o que evitar no pré-projeto)

| Clichê comum em propostas | O que acerta | Onde fica raso ou tecnicamente falho |
| :--- | :--- | :--- |
| "Conectar um inversor solar comercial à rede CA e ligar um carregador comum de VE na tomada" | Usa equipamentos prontos de mercado e dispensa desenvolvimento de hardware. | Impõe conversão redundante **CC → CA → CC**, acumulando perdas de chaveamento/condução em dois estágios completos e impedindo coordenação direta entre a geração FV e a recarga do VE. |
| "Usar apenas MPPT Perturbe & Observe (P&O) de passo fixo sem gestão do barramento CC" | Algoritmo simples e fácil de codificar. | Gera oscilações em regime permanente, perda de rastreamento sob variações bruscas de irradiância (nuvens rápidas) e flutuações no barramento CC que afetam o perfil de carga da bateria. |
| "Projetar o controle apenas no domínio contínuo ideal (simulação pura sem discretização)" | Facilita a análise teórica inicial da planta. | Ignora efeitos reais de implementação em microcontroladores (tempo de amostragem, atraso computacional, resolução de ADC e PWM), criando um abismo entre simulação e bancada. |
| "Focar apenas em recarregar o carro rápido, ignorando a rede elétrica" | Atende à conveniência imediata do usuário do VE. | Degrada a qualidade da energia da rede de distribuição (alta THD, baixo fator de potência e sobrecarga em horários de ponta), contrariando normas técnicas (IEEE 519 / PRODIST). |

---

## 3 · Matriz 3 × 3 de Alternativas e Seleção do Recorte

Cada célula apresenta uma proposta candidata (**Nome** · resumo técnico):

| | 1 · Microgeração FV | 2 · Recarga de VE (Bateria) | 3 · Rede de Distribuição BT |
| :--- | :--- | :--- | :--- |
| **A · Conversor Multiporta em Barramento CC** | **A1 · Estágio FV Multi-string CC–CC** · Conversor intercalado para extração solar com redução de ripple de corrente na entrada. | **A2 · Carregador Solar Direto CC–CC** · Acoplamento FV-VE em barramento CC eliminando a dupla conversão CC–CA–CC. | **A3 · Arquitetura Integrada FV–VE–Rede** · Barramento CC comum conectando estágio FV, carregador bidirecional de VE e inversor de interface com a rede. |
| **B · Controle Digital Embarcado (MCU/DSP)** | **B1 · MPPT Digital Embarcado** · Implementação discreta de MPPT adaptativo em microcontrolador com foco em baixo custo computacional. | **B2 · Controlador CC/CV Embarcado** · Controle digital em tempo real dos modos de recarga e proteção térmica/elétrica da bateria do VE. | **B3 · Supervisão e Controle Digital Coordenado** · Arquitetura embarcada discretizada gerenciando fluxo de potência entre FV, VE e rede em múltiplos modos operacionais. |
| **C · Eficiência & Qualidade da Energia** | **C1 · MPPT Robusto sob Sombreamento** · Otimização de rendimento energético sob variações rápidas de irradiância e temperatura. | **C2 · Redução de Perdas de Chaveamento** · Otimização de modulação PWM e estratégia de despacho para maximizar eficiência global da recarga. | **C3 · Carregamento com Mitigação de THD e Alto FP** · Controle da interface CC–CA garantindo baixa distorção harmônica (IEEE 519 / PRODIST) e suporte bidirecional G2V/V2G. |

### Mapa Impacto Científico × Viabilidade em 24 Meses (Mestrado Acadêmico)

| | Viabilidade Alta (24 meses) | Viabilidade Baixa / Risco Alto |
| :--- | :--- | :--- |
| **Impacto Alto** | **A3** (Arquitetura FV–VE–Rede em barramento CC), **B3** (Controle digital coordenado discretizado), **C3** (Qualidade de energia: THD + FP + G2V/V2G) | Construção de carregador rápido comercial de alta potência ($\ge 50\text{ kW}$) em escala real |
| **Impacto Moderado** | **A2** (Carregador solar isolado sem rede), **B1** (Apenas MPPT isolado), **B2** (Apenas CC/CV isolado) | **A1** (Multi-string sem integração com VE), **C1** (Apenas sombreamento sem interface de recarga) |

### Teste de Rigor Científico (Sustentabilidade da Proposta)

| Proposta Combinada | Ganho técnico mensurável | Por que uma solução convencional não resolve? | Se sustenta? |
| :--- | :--- | :--- | :--- |
| **A3 + B3 + C3 (Proposta Integrada)** | Aumento da eficiência global de conversão (eliminação de conversão dupla FV→VE), redução da THD de corrente na rede ($< 5\%$, IEEE 519), fator de potência próximo de 1 e validação de controle digital discretizado. | Sistemas convencionais operam com conversores desacoplados (FV→CA e CA→VE), sofrem maiores perdas e não coordenam dinamicamente a intermitência solar com a demanda do VE e a qualidade da energia da rede. | **SIM — núcleo ideal para Mestrado na Linha L2.** |
| Apenas A2 (Carregador FV isolado *off-grid*) | Alta eficiência CC–CC direta. | Depende 100% da disponibilidade solar; sem interface com a rede, não garante recarga contínua nem aborda os desafios de qualidade da energia na rede de distribuição (pilar da L2). | **NÃO (incompleto para L2).** |
| Apenas C1 (MPPT isolado) | Melhoria pontual de rendimento no painel. | Tema já amplamente saturado quando tratado isoladamente sem a integração ao sistema de recarga e à rede elétrica. | **NÃO (baixa originalidade isolada).** |

---

## 4 · Motores de Refinamento (Ajuste de Escopo para Exequibilidade)

| Motor | Decisão de Engenharia | O que mudou na proposta |
| :--- | :--- | :--- |
| **Juntar** | Integrar **A3 + B3 + C3** em um único sistema coerente de 3 portas (FV + Bateria do VE + Rede Elétrica) sobre barramento CC comum. | O projeto deixa de ser uma lista solta de conversores e passa a ser um **sistema integrado de conversão e controle digital** com foco simultâneo em **Eficiência** e **Qualidade da Energia** (os dois pilares exatos da L2). |
| **Reescalar** | Definir validação em **duas etapas progressivas**: (1) Modelagem matemática e simulação computacional detalhada em ambiente de eletrônica de potência (até a qualificação — 12 meses); (2) Discretização e validação do controle digital embarcado em microcontrolador/DSP via *Processor-in-the-Loop* (PIL) / *Hardware-in-the-Loop* (HIL) ou protótipo em escala reduzida de bancada (até a defesa — 24 meses). | Torna o projeto **100% honesto e exequível** para um candidato vindo de Licenciatura em Computação (com base em ESP32 e que aprenderá a ferramenta de simulação sob orientação), sem prometer um carregador industrial de alta potência irrealista. |
| **Restringir** | Focar em **estação de recarga monofásica ou trifásica de baixa potência/escala residencial-institucional** (ex.: arquitetura de referência de 3,3 kW a 7,4 kW em simulação e escala reduzida em bancada), avaliando modos operacionais bem definidos (FV→VE, FV+Rede→VE, FV→Rede e opcionalmente VE→Rede/V2G). | Evita explosão de complexidade (alta tensão, normas de recarga ultrarrápida CCS/CHAdeMO de 150 kW, projeto químico de células de lítio) e concentra o esforço na **modelagem, estratégia de controle digital e métricas de eficiência/qualidade**. |

---

## 5 · O que fica, o que sai e Questão de Pesquisa

### O que FICA no escopo
1. Modelagem matemática e simulação computacional de uma arquitetura de conversão de potência em barramento CC comum integrando geração fotovoltaica, bateria de VE e rede elétrica de baixa tensão.
2. Projeto e discretização das malhas de controle digital (MPPT no estágio FV, controle CC/CV bidirecional no estágio do VE e controle de barramento CC + corrente senoidal com baixo THD e alto fator de potência na interface com a rede).
3. Análise comparativa de desempenho (eficiência de conversão, THD, fator de potência e resposta transitória) frente à arquitetura convencional em acoplamento CA (dupla conversão) e/ou estratégias de controle clássicas.
4. Implementação e validação do algoritmo de controle digital embarcado em microcontrolador/DSP (ex.: validação PIL/HIL ou bancada em escala reduzida nos laboratórios da UACSA/PPGESE).

### O que SAI do escopo (deliberação explícita)
- Construção de eletroposto comercial de alta potência em escala real ou certificação comercial junto a concessionárias.
- Projeto eletroquímico ou estimação avançada de degradação interna de células de baterias de íon-lítio (usa-se modelo elétrico equivalente padrão).
- Desenvolvimento de aplicativos móveis, sistemas de faturamento/pagamento ou plataformas em nuvem (evita dispersão para fora da Linha L2).

### Título Provisório Refinado
> **Modelagem e Controle Digital Embarcado de um Sistema de Conversão Fotovoltaico em Barramento CC Comum para Recarga de Veículos Elétricos com Foco em Eficiência e Qualidade da Energia**

### Questão de Pesquisa (Explícita e Falseável — Seção I do Anexo III)
> *"Em que medida uma arquitetura de conversão multiporta em barramento CC comum, gerenciada por uma estratégia de controle digital embarcado coordenado, é capaz de elevar a eficiência global da recarga fotovoltaica de veículos elétricos e manter os indicadores de qualidade da energia na interface com a rede elétrica dentro dos limites normativos (IEEE 519 e PRODIST Módulo 8), sob condições dinâmicas de variação de irradiância e demanda de carga, em comparação à arquitetura convencional de acoplamento CA?"*
