# 📊 Sistema Inteligente de Análise e Benchmarking Educacional Global (EdStats World Bank)

Este projeto consiste em uma solução automatizada de ponta a ponta que integra interfaces visuais de captura de dados, um backend performático em Python otimizado para manipulação de grandes volumes de dados (Big Data), e Inteligência Artificial generativa para criar relatórios executivos e comparativos de alto nível sobre indicadores educacionais globais.

---

## 🚀 Arquitetura do Sistema

A solução foi desenhada para operar de forma assíncrona e resiliente, dividida em três camadas principais:

1. **Frontend / Interface de Usuário (n8n Forms):** Um formulário dinâmico e amigável que lista os países da World Bank Education /regiões e anos de referência, blindado contra erros de digitação do usuário utilizando componentes Dropdown estruturados.
2. **Camada de Processamento de Dados (Python & Flask Backend):** Servidor local focado em performance. Devido ao tamanho massivo da base de dados original do World Bank (`EdStats`), o motor foi construído utilizando processamento em *chunks* (pedaços de memória), isolando indicadores essenciais e evitando estouro de memória RAM (`MemoryError`).
3. **Camada de Inteligência Artificial (n8n AI Agent):** Um agente cognitivo conectado a um modelo de linguagem de larga escala que consome os dados estruturados pelo Python, correlaciona o país selecionado com as métricas de benchmarking globais e gera um relatório crítico e analítico formatado em Markdown.

---

## 🛠️ Tecnologias Utilizadas

* **n8n:** Orquestração de workflows, gerenciamento do formulário de entrada, controle de concorrência (`Wait Node`) e execução do Agente de IA.
* **Python 3.x:** Linguagem base do motor de dados.
* **Pandas:** Manipulação eficiente de DataFrames e leitura segmentada de arquivos de grande porte.
* **Flask:** Criação de API REST local para comunicação segura via Webhook/HTTP Request com o n8n.
* **Markdown:** Formatação técnica do produto final entregue ao usuário (`relatorio_final_agente.md`).

---

### 🔄 Estratégia de Arquitetura: Transição de Modelos (Groq para OpenAI)
* **Fase de Desenvolvimento (PoC):** Durante a prototipagem e testes iniciais do fluxo de dados e infraestrutura de rede, utilizou-se a infraestrutura da API do **Groq** devido ao seu modelo de gratuidade de créditos, permitindo iterações rápidas sem custos de desenvolvimento.
* **Fase de Produção (Homologação):** Para atender estritamente aos requisitos de conformidade e governança propostos no PDF do desafio, o ecossistema foi migrado em definitivo para os modelos oficiais da **OpenAI**. O assistente de programação atuou na validação dos nós do n8n, garantindo que a transição de provedor de IA ocorresse de forma transparente, mantendo a consistência dos relatórios analíticos gerados e a compatibilidade das chaves JSON.

---
## 🔧 Como Executar o Projeto

### 1. Pré-requisitos
Certifique-se de ter instalado em sua máquina o Python 3.x e o n8n instalado globalmente via npm ou desktop.

### 2. Configurando o Backend Python
Navegue até a pasta onde clonou o projeto e instale as dependências necessárias:
```bash
pip install flask pandas requests