# 💰 Finn - Consultor Financeiro Inteligente

> Agente de IA Generativa que analisa o perfil financeiro do cliente, responde dúvidas e fornece recomendações personalizadas utilizando uma base de conhecimento local.

## 💡 O que é o Finn?

O Finn é um consultor financeiro inteligente desenvolvido com IA Generativa. Seu objetivo é auxiliar clientes na compreensão de sua situação financeira por meio da análise do perfil do investidor, histórico de transações, histórico de atendimentos e produtos financeiros disponíveis.

Ao contrário de um chatbot genérico, o Finn utiliza apenas as informações presentes na base de conhecimento para responder perguntas, reduzindo o risco de alucinações e aumentando a confiabilidade das respostas.

### O que o Finn faz

- ✅ Analisa o histórico de transações do cliente
- ✅ Identifica padrões de gastos
- ✅ Sugere oportunidades de economia
- ✅ Explica produtos financeiros
- ✅ Recomenda produtos compatíveis com o perfil do investidor
- ✅ Responde dúvidas utilizando apenas a base de conhecimento

### O que o Finn NÃO faz

- ❌ Não realiza movimentações bancárias
- ❌ Não aprova crédito
- ❌ Não executa investimentos automaticamente
- ❌ Não garante rentabilidade
- ❌ Não inventa informações que não estejam na base de conhecimento
- ❌ Não substitui um consultor financeiro profissional

---

# 🏗️ Arquitetura

```mermaid
flowchart TD
    A[Usuário] --> B["Streamlit (Interface)"]
    B --> C["Ollama (gpt-oss)"]
    C --> D["Base de Conhecimento (CSV/JSON)"]
    D --> C
    C --> E["Resposta Personalizada"]
```

### Stack utilizada

- **Interface:** Streamlit
- **LLM:** Ollama (modelo local `gpt-oss`)
- **Linguagem:** Python
- **Base de Conhecimento:** Arquivos JSON e CSV
- **Bibliotecas:** Pandas, Requests, JSON

---

# 📁 Estrutura do Projeto

```
├── data/
│   ├── perfil_investidor.json
│   ├── transacoes.csv
│   ├── historico_atendimento.csv
│   └── produtos_financeiros.json
│
├── docs/
│   ├── 01-documentacao-agente.md
│   ├── 02-base-conhecimento.md
│   ├── 03-prompts.md
│   ├── 04-metricas.md
│   └── 05-pitch.md
│
├── src/
│   └── app.py
│
└── README.md
```

---

# 🚀 Como Executar

## 1. Instalar o Ollama

Faça o download do Ollama:

https://ollama.com

Depois baixe o modelo utilizado:

```bash
ollama pull gpt-oss
```

Inicie o servidor:

```bash
ollama serve
```

---

## 2. Instalar as dependências

```bash
pip install streamlit pandas requests
```

---

## 3. Executar a aplicação

```bash
streamlit run src/app.py
```

A aplicação será aberta automaticamente no navegador.

---

# 🎯 Exemplos de Uso

### Pergunta

> Quais foram meus maiores gastos?

### Resposta

> Com base nas transações disponíveis, seus maiores gastos estão concentrados em supermercado e alimentação. Caso seu objetivo seja economizar, posso ajudá-lo a identificar despesas recorrentes e sugerir possíveis reduções.

---

### Pergunta

> Existe algum investimento indicado para mim?

### Resposta

> De acordo com seu perfil de investidor, encontrei produtos compatíveis disponíveis na base de conhecimento. Posso explicar as características de cada um deles para ajudá-lo na tomada de decisão.

---

### Pergunta

> Como posso economizar?

### Resposta

> Analisando seu histórico de transações, identifiquei algumas despesas recorrentes que podem ser revisadas. Posso detalhar cada uma delas e sugerir alternativas para melhorar seu planejamento financeiro.

---

# 📊 Estratégias de Segurança

O Finn foi desenvolvido para minimizar respostas incorretas (alucinações).

As principais estratégias adotadas são:

- Utilizar apenas informações presentes na base de conhecimento.
- Não criar valores financeiros inexistentes.
- Informar claramente quando não houver dados suficientes.
- Explicar o motivo das recomendações.
- Recomendar apenas produtos compatíveis com o perfil do investidor.

---

# 📈 Métricas de Avaliação

| Métrica | Objetivo |
|----------|----------|
| **Assertividade** | Responder corretamente às perguntas do usuário |
| **Segurança** | Evitar respostas sem base nos dados disponíveis |
| **Coerência** | Manter consistência com o perfil do cliente |
| **Personalização** | Adaptar as respostas utilizando os dados do cliente |

---

# 🚀 Diferenciais

- 💰 Recomendações personalizadas com base no perfil do investidor.
- 📊 Análise automática do histórico financeiro do cliente.
- 🤖 IA Generativa executada localmente utilizando Ollama.
- 🔒 Estratégia de anti-alucinação baseada em uma base de conhecimento estruturada.
- ⚡ Aplicação simples, rápida e executada totalmente em Python.

---

# 📝 Documentação

A documentação completa do projeto está disponível na pasta **docs/**.

Ela contém:

- Documentação do agente;
- Estratégia da base de conhecimento;
- Engenharia de prompts;
- Métricas de avaliação;
- Roteiro do pitch.

---

# 👨‍💻 Tecnologias Utilizadas

- Python
- Streamlit
- Ollama
- GPT-OSS
- Pandas
- Requests
- JSON