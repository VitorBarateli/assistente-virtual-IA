# Base de Conhecimento

## Dados Utilizados

O agente utiliza os dados mockados disponibilizados na pasta `data` como sua base de conhecimento. Esses arquivos fornecem o contexto necessário para responder perguntas e gerar recomendações personalizadas.

| Arquivo | Formato | Utilização no Agente |
|---------|---------|---------------------|
| `historico_atendimento.csv` | CSV | Consultar interações anteriores do cliente e evitar recomendações repetidas. |
| `perfil_investidor.json` | JSON | Identificar o perfil do cliente (conservador, moderado ou arrojado) para personalizar as recomendações. |
| `produtos_financeiros.json` | JSON | Buscar produtos financeiros compatíveis com o perfil do investidor e suas necessidades. |
| `transacoes.csv` | CSV | Analisar padrões de gastos, identificar despesas recorrentes e detectar possíveis oportunidades de economia. |

---

## Adaptações nos Dados

> Você modificou ou expandiu os dados mockados? Descreva aqui.

Neste projeto foram utilizados os arquivos mockados disponibilizados pelo repositório, sem alterações em sua estrutura.

Caso seja necessário expandir o projeto futuramente, novos clientes, produtos financeiros e históricos de transações podem ser adicionados aos arquivos JSON e CSV, permitindo simular diferentes cenários de uso.

---

## Estratégia de Integração

### Como os dados são carregados?
> Descreva como seu agente acessa a base de conhecimento.

Quando a aplicação é iniciada, os arquivos presentes na pasta `data` são carregados na memória.

- Os arquivos CSV são carregados utilizando a biblioteca **Pandas**.
- Os arquivos JSON são carregados utilizando a biblioteca **json** do Python.

Esses dados permanecem disponíveis durante toda a execução da aplicação.

### Como os dados são usados no prompt?
> Os dados vão no system prompt? São consultados dinamicamente?

O *System Prompt* contém apenas as instruções que definem o comportamento do agente.

Sempre que o usuário realiza uma pergunta, a aplicação monta um contexto utilizando as informações carregadas da base de conhecimento e envia esse contexto juntamente com a pergunta para o modelo de linguagem (Ollama).

Dessa forma, o modelo consegue responder utilizando os dados do cliente, mantendo as respostas coerentes com a base de conhecimento e reduzindo a possibilidade de alucinações.

---

## Exemplo de Contexto Montado

> Mostre um exemplo de como os dados são formatados para o agente.

```text
=========================
PERFIL DO CLIENTE
=========================

Nome: João Silva
Idade: 35 anos
Perfil do Investidor: Moderado
Objetivo Principal: Formação de patrimônio

Patrimônio Total: R$ 120.000
Reserva de Emergência: R$ 18.000

=========================
ÚLTIMAS TRANSAÇÕES
=========================

05/03/2025 - Supermercado - R$ 420,50
07/03/2025 - Restaurante - R$ 85,90
10/03/2025 - Streaming - R$ 39,90
12/03/2025 - Farmácia - R$ 64,80

=========================
HISTÓRICO DE ATENDIMENTOS
=========================

- Cliente demonstrou interesse em investimentos de renda fixa.
- Solicitou orientações sobre controle de gastos.

=========================
PRODUTOS FINANCEIROS DISPONÍVEIS
=========================

- CDB Liquidez Diária
- Tesouro Selic
- Fundo Multimercado Moderado
```
