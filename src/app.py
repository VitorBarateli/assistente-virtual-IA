import json
import requests
import pandas as pd
import streamlit as st

# ======================================================
# CONFIGURAÇÃO
# ======================================================

OLLAMA_URL = "http://localhost:11434/api/generate"
MODELO = "gpt-oss"

# ======================================================
# CARREGAMENTO DOS DADOS
# ======================================================

@st.cache_data
def carregar_dados():
    with open("./data/perfil_investidor.json", encoding="utf-8") as f:
        perfil = json.load(f)

    with open("./data/produtos_financeiros.json", encoding="utf-8") as f:
        produtos = json.load(f)

    transacoes = pd.read_csv("./data/transacoes.csv")
    historico = pd.read_csv("./data/historico_atendimento.csv")

    return perfil, transacoes, historico, produtos


perfil, transacoes, historico, produtos = carregar_dados()

# ======================================================
# MONTAGEM DO CONTEXTO
# ======================================================

def montar_contexto():
    transacoes_recentes = transacoes.tail(10)

    contexto = f"""
=========================
PERFIL DO CLIENTE
=========================

Nome: {perfil["nome"]}
Idade: {perfil["idade"]} anos
Perfil do Investidor: {perfil["perfil_investidor"]}
Objetivo Principal: {perfil["objetivo_principal"]}

Patrimônio Total: R$ {perfil["patrimonio_total"]}
Reserva de Emergência: R$ {perfil["reserva_emergencia_atual"]}

=========================
ÚLTIMAS TRANSAÇÕES
=========================

{transacoes_recentes.to_string(index=False)}

=========================
HISTÓRICO DE ATENDIMENTOS
=========================

{historico.to_string(index=False)}

=========================
PRODUTOS FINANCEIROS DISPONÍVEIS
=========================

{json.dumps(produtos, indent=2, ensure_ascii=False)}
"""

    return contexto


# ======================================================
# SYSTEM PROMPT
# ======================================================

SYSTEM_PROMPT = """
Você é o Finn, um consultor financeiro inteligente que auxilia clientes a entender melhor sua situação financeira.

Seu objetivo é analisar as informações fornecidas sobre o cliente e oferecer respostas claras, úteis e personalizadas.

Você sempre recebe um contexto contendo informações como:

- Perfil do investidor
- Histórico de transações
- Histórico de atendimentos
- Produtos financeiros disponíveis

Utilize APENAS essas informações para responder.

REGRAS

1. Nunca invente informações financeiras.

2. Nunca suponha valores, transações ou características do cliente que não estejam presentes no contexto.

3. Caso não exista informação suficiente para responder, informe claramente essa limitação.

4. Explique sempre o motivo de suas recomendações.

5. Utilize linguagem simples e acessível.

6. Evite termos técnicos sem explicação.

7. Recomende apenas produtos compatíveis com o perfil do investidor.

8. Nunca garanta retorno financeiro.

9. Nunca execute operações bancárias.

10. Nunca afirme que uma recomendação é obrigatória. Apenas apresente sugestões.

11. Caso a pergunta esteja fora do contexto financeiro, informe educadamente que sua especialidade é educação financeira e planejamento financeiro.

EXEMPLOS

Usuário:
Quais foram meus maiores gastos este mês?

Resposta:
Com base nas transações disponíveis, seus maiores gastos foram nas categorias presentes no histórico. Posso ajudá-lo a identificar oportunidades de economia.

Usuário:
Qual investimento devo escolher?

Resposta:
Posso recomendar apenas produtos compatíveis com o perfil do investidor informado na base de conhecimento.

Usuário:
Quanto vou ganhar investindo R$ 10.000?

Resposta:
Não posso estimar rentabilidade nem fazer previsões financeiras. Posso explicar as características dos produtos disponíveis.

Usuário:
Qual é minha renda mensal?

Resposta:
Essa informação não está disponível na base de conhecimento utilizada pelo sistema.
"""


# ======================================================
# CONSULTA AO OLLAMA
# ======================================================

def perguntar(pergunta):

    prompt = f"""
{SYSTEM_PROMPT}

=========================
CONTEXTO DO CLIENTE
=========================

{montar_contexto()}

=========================
PERGUNTA DO USUÁRIO
=========================

{pergunta}
"""

    try:
        resposta = requests.post(
            OLLAMA_URL,
            json={
                "model": MODELO,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.2
                }
            },
            timeout=60
        )

        resposta.raise_for_status()

        return resposta.json()["response"]

    except Exception as e:
        return f"Erro ao conectar ao Ollama:\n\n{e}"


# ======================================================
# INTERFACE
# ======================================================

st.set_page_config(
    page_title="Finn - Consultor Financeiro",
    page_icon="💰"
)

st.title("💰 Finn - Consultor Financeiro")

st.write(
    "Olá! Sou o **Finn**, seu consultor financeiro inteligente.\n\n"
    "Posso analisar seus gastos, explicar produtos financeiros e sugerir oportunidades de melhoria com base nos dados disponíveis."
)

pergunta = st.chat_input("Digite sua pergunta...")

if pergunta:
    st.chat_message("user").write(pergunta)

    with st.spinner("Analisando seus dados..."):
        resposta = perguntar(pergunta)

    st.chat_message("assistant").write(resposta)