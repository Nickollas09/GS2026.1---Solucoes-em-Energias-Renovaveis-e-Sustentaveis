# Global Solution GS2026.1: Solucoes-em-Energias-Renovaveis-e-Sustentaveis

## Sobre o Projeto
Este projeto é a solução oficial desenvolvida para a **Global Solution da disciplina de Ciência da Computação**. Trata-se de um sistema computacional capaz de coletar, interpretar e exibir dados simulados de telemetria de uma missão espacial de exploração. 

Focado em **energias renováveis e sustentabilidade**, o software atua como o cérebro eletrônico de uma nave espacial, gerenciando eficientemente a captação de energia solar fotovoltaica, controlando o consumo de energia armazenada nas baterias, gerenciando as flutuações de temperatura externa e aplicando algoritmos inteligentes para corte de cargas não essenciais em cenários críticos.

---

## Requisitos Técnicos Atendidos
* **Monitoramento em Tempo Real:** Captura contínua de temperatura, nível de sinal, capacidade das baterias, potência gerada (kW), potência consumida (kW) e eficiência solar.
* **Geração Automática de Alertas:** Detecção imediata de superaquecimento, congelamento, déficit de energia e queda crítica de bateria.
* **Tomada de Decisão Automatizada (IA Baseada em Regras):** * Desativação de módulos não essenciais (ex: Laboratório de Pesquisa) para manter vivos os sistemas de Suporte de Vida.
    * Realinhamento dinâmico automático de painéis solares em caso de baixa eficiência captada.
    * Ativação de contramedidas físicas como aquecedores ou resfriamento líquido de emergência.
* **Interface Limpa e Inteligente (Usabilidade):** Dashboard intuitivo em formato CLI estruturado, facilitando a visualização rápida e tomada de ação humana se necessário.

---

## Conceitos de Energia e Sustentabilidade Aplicados
1.  **Potência ($P$) e Energia ($E$):** O sistema monitora a potência gerada via energia solar em kilowatts ($kW$), calculando a taxa instantânea de consumo contra o armazenamento de carga disponível.
2.  **Sustentabilidade em Ambientes Fechados:** Em missões espaciais, recursos são severamente finitos. O algoritmo preza pelo consumo inteligente e sustentável de recursos, mitigando o desperdício energético e priorizando a sobrevivência da tripulação.

---

## Como Executar o Projeto

### Pré-requisitos
* Possuir o **Python 3.x** instalado em sua máquina.

### Passo a Passo
1. Clone este repositório para a sua máquina local:
   ```bash
   git clone https://github.com/Nickollas09/GS2026.1---Solucoes-em-Energias-Renovaveis-e-Sustentaveis.git
2. Navegue até a pasta do projeto:
   cd NOME_DO_REPOSITORIO

3. python main.py
   
---

## INTEGRANTES DO GRUPO:
1. Nickollas Korner - RM: 569655
2. Lucas Santana - RM: 573197
3. Pierre Biason - RM: 569718
