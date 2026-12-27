# import sqlite3
# from pathlib import Path
# import streamlit as st

# st.set_page_config(
#     page_title="Tabela de Depósitos 1-140",
#     layout="wide",
#     initial_sidebar_state="collapsed",
# )
# st.title("💰 Meta de R$ 9.870,00 - Depósitos 1 a 140")
# st.caption("Clique no número após realizar o depósito. O valor somado é o próprio número marcado.")

# DB_PATH = Path(__file__).parent / "depositos.db"

# def init_db():
#     conn = sqlite3.connect(DB_PATH)
#     cur = conn.cursor()
#     cur.execute("""
#         CREATE TABLE IF NOT EXISTS depositos (
#             numero INTEGER PRIMARY KEY,
#             marcado INTEGER NOT NULL DEFAULT 1
#         )
#     """)
#     conn.commit()
#     conn.close()

# def carregar_marcados() -> set[int]:
#     conn = sqlite3.connect(DB_PATH)
#     cur = conn.cursor()
#     cur.execute("SELECT numero FROM depositos WHERE marcado = 1")
#     dados = {row[0] for row in cur.fetchall()}
#     conn.close()
#     return dados

# def salvar_marcado(numero: int):
#     conn = sqlite3.connect(DB_PATH)
#     cur = conn.cursor()
#     cur.execute("INSERT OR REPLACE INTO depositos (numero, marcado) VALUES (?, 1)", (numero,))
#     conn.commit()
#     conn.close()

# def remover_marcado(numero: int):
#     conn = sqlite3.connect(DB_PATH)
#     cur = conn.cursor()
#     cur.execute("DELETE FROM depositos WHERE numero = ?", (numero,))
#     conn.commit()
#     conn.close()

# def limpar_todos():
#     conn = sqlite3.connect(DB_PATH)
#     cur = conn.cursor()
#     cur.execute("DELETE FROM depositos")
#     conn.commit()
#     conn.close()
#     st.session_state.marcados = set()

# init_db()
# if "marcados" not in st.session_state:
#     st.session_state.marcados = carregar_marcados()

# # ---- CSS responsivo (desktop + celular) ----
# st.markdown("""
# <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">

# <style>
# /* Reduz margens laterais para ganhar espaço no celular */
# .block-container {
#     padding-top: 1rem !important;
#     padding-bottom: 1rem !important;
#     padding-left: 0.3rem !important;
#     padding-right: 0.3rem !important;
#     max-width: 100% !important;
# }

# /* Força todas as linhas de colunas a ficarem lado a lado (não empilhar no celular) */
# div[data-testid="stHorizontalBlock"] {
#     flex-wrap: nowrap !important;
#     gap: 0.15rem !important;
#     align-items: stretch !important;
# }

# /* Cada coluna ocupa fração igual e não quebra */
# div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
#     min-width: 0 !important;
#     flex: 1 1 0 !important;
# }

# /* Botões da grade: quadrados, sem padding, sem cortar texto */
# div.grade-depositos div[data-testid="stButton"] > button {
#     width: 100% !important;
#     aspect-ratio: 1 / 1;
#     padding: 0 !important;
#     font-size: clamp(6px, 1.8vw, 10px) !important;
#     font-weight: 600;
#     border: 1px solid #333;
#     border-radius: 2px;
#     background-color: #ffffff;
#     color: #000000;
#     min-height: 0 !important;
#     height: auto !important;
#     display: flex;
#     align-items: center;
#     justify-content: center;
#     line-height: 1;
#     overflow: visible !important;
#     text-overflow: clip !important;
#     white-space: nowrap !important;
# }

# /* Garante que o texto interno do botão não seja cortado com "..." */
# div.grade-depositos div[data-testid="stButton"] > button p,
# div.grade-depositos div[data-testid="stButton"] > button div {
#     margin: 0 !important;
#     padding: 0 !important;
#     overflow: visible !important;
#     text-overflow: clip !important;
#     white-space: nowrap !important;
#     font-size: inherit !important;
#     line-height: 1 !important;
#     width: auto !important;
#     min-width: 0 !important;
# }

# div.grade-depositos div[data-testid="stButton"] > button:hover {
#     background-color: #f0f0f0;
#     border-color: #000;
# }
# div.grade-depositos div[data-testid="stButton"] > button[kind="primary"] {
#     background-color: #2ecc71 !important;
#     color: white !important;
#     border: 1px solid #27ae60 !important;
# }

# /* Ajustes específicos para celular */
# @media (max-width: 640px) {
#     div[data-testid="stMetricValue"] {
#         font-size: 16px !important;
#     }
#     div[data-testid="stMetricLabel"] {
#         font-size: 11px !important;
#     }
#     h1 {
#         font-size: 20px !important;
#     }
#     .stCaption {
#         font-size: 12px !important;
#     }

#     /* No celular, fonte um pouco menor para caberem 3 dígitos sem cortar */
#     div.grade-depositos div[data-testid="stButton"] > button {
#         font-size: clamp(6px, 1.8vw, 10px) !important;
#         border-width: 1px !important;
#     }
# }
# </style>
# """, unsafe_allow_html=True)

# total_marcados = len(st.session_state.marcados)
# soma_total = sum(st.session_state.marcados)

# c1, c2, c3, c4 = st.columns(4)
# c1.metric("Depósitos concluídos", f"{total_marcados} / 140")
# c2.metric("Faltam", f"{140 - total_marcados}")
# c3.metric("Somatória total", f"R$ {soma_total:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
# c4.metric("Progresso", f"{(total_marcados / 140) * 100:.1f}%")

# st.progress(total_marcados / 140)

# if st.session_state.marcados:
#     lista = sorted(st.session_state.marcados)
#     st.write("**Números depositados:**", ", ".join(map(str, lista)))
#     st.success(f"💰 **Total depositado: R$ {soma_total:,.2f}**".replace(",", "X").replace(".", ",").replace("X", "."))
# else:
#     st.info("Nenhum depósito marcado ainda. Clique nos números conforme for depositando.")

# st.divider()

# st.markdown('<div class="grade-depositos">', unsafe_allow_html=True)
# for linha in range(14):
#     cols = st.columns(10, gap="small")
#     for col_idx in range(10):
#         numero = linha * 10 + col_idx + 1
#         marcado = numero in st.session_state.marcados
#         with cols[col_idx]:
#             if st.button(str(numero), key=f"btn_{numero}", type="primary" if marcado else "secondary", width="stretch"):
#                 if marcado:
#                     st.session_state.marcados.remove(numero)
#                     remover_marcado(numero)
#                 else:
#                     st.session_state.marcados.add(numero)
#                     salvar_marcado(numero)
#                 st.rerun()
# st.markdown('</div>', unsafe_allow_html=True)

# st.divider()
# col_vazia, col_limpar = st.columns([4, 1])
# with col_limpar:
#     confirmar = st.checkbox("Confirmar limpeza", key="confirmar_limpar")
#     if st.button("🗑️ Limpar todos os depósitos", disabled=not confirmar, width="stretch"):
#         limpar_todos()
#         st.rerun()




import sqlite3
from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="Tabela de Depósitos 1-140",
    layout="wide",
    initial_sidebar_state="collapsed",
)
st.title("💰 Meta de R$ 9.870,00 - Depósitos 1 a 140")
st.caption("Clique no número após realizar o depósito. O valor somado é o próprio número marcado.")

DB_PATH = Path(__file__).parent / "depositos.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS depositos (
            numero INTEGER PRIMARY KEY,
            marcado INTEGER NOT NULL DEFAULT 1
        )
    """)
    conn.commit()
    conn.close()

def carregar_marcados() -> set[int]:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT numero FROM depositos WHERE marcado = 1")
    dados = {row[0] for row in cur.fetchall()}
    conn.close()
    return dados

def salvar_marcado(numero: int):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("INSERT OR REPLACE INTO depositos (numero, marcado) VALUES (?, 1)", (numero,))
    conn.commit()
    conn.close()

def remover_marcado(numero: int):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("DELETE FROM depositos WHERE numero = ?", (numero,))
    conn.commit()
    conn.close()

def limpar_todos():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("DELETE FROM depositos")
    conn.commit()
    conn.close()
    st.session_state.marcados = set()

init_db()
if "marcados" not in st.session_state:
    st.session_state.marcados = carregar_marcados()

# ---- CSS responsivo (desktop + celular) ----
st.markdown("""
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">

<style>
/* Garante que o topo não cubra o título no celular */
header[data-testid="stHeader"] {
    background: transparent !important;
    height: auto !important;
}

/* Margens reduzidas, mas com espaço no topo para o título aparecer */
.block-container {
    padding-top: 2.2rem !important;
    padding-bottom: 1rem !important;
    padding-left: 0.3rem !important;
    padding-right: 0.3rem !important;
    max-width: 100% !important;
}

/* Força as linhas de colunas a ficarem lado a lado */
div[data-testid="stHorizontalBlock"] {
    flex-wrap: nowrap !important;
    gap: 0.15rem !important;
    align-items: stretch !important;
}

div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
    min-width: 0 !important;
    flex: 1 1 0 !important;
}

/* Título sempre visível */
h1 {
    font-size: 22px !important;
    line-height: 1.2 !important;
    margin-top: 0.2rem !important;
    margin-bottom: 0.2rem !important;
    color: inherit !important;
    visibility: visible !important;
    display: block !important;
}

/* Botões da grade */
div.grade-depositos div[data-testid="stButton"] > button {
    width: 100% !important;
    aspect-ratio: 1 / 1;
    padding: 0 !important;
    font-size: clamp(7px, 2.0vw, 12px) !important;
    font-weight: 600;
    border: 1px solid #333;
    border-radius: 2px;
    background-color: #ffffff;
    color: #000000;
    min-height: 0 !important;
    height: auto !important;
    display: flex;
    align-items: center;
    justify-content: center;
    line-height: 1;
    overflow: visible !important;
    text-overflow: clip !important;
    white-space: nowrap !important;
}

div.grade-depositos div[data-testid="stButton"] > button p,
div.grade-depositos div[data-testid="stButton"] > button div {
    margin: 0 !important;
    padding: 0 !important;
    overflow: visible !important;
    text-overflow: clip !important;
    white-space: nowrap !important;
    font-size: inherit !important;
    line-height: 1 !important;
    width: auto !important;
    min-width: 0 !important;
}

div.grade-depositos div[data-testid="stButton"] > button:hover {
    background-color: #f0f0f0;
    border-color: #000;
}
div.grade-depositos div[data-testid="stButton"] > button[kind="primary"] {
    background-color: #2ecc71 !important;
    color: white !important;
    border: 1px solid #27ae60 !important;
}

/* Ajustes específicos para celular */
@media (max-width: 640px) {
    .block-container {
        padding-top: 2.5rem !important;
    }

    div[data-testid="stMetricValue"] {
        font-size: 15px !important;
    }
    div[data-testid="stMetricLabel"] {
        font-size: 10px !important;
        white-space: normal !important;
    }
    h1 {
        font-size: 18px !important;
    }
    .stCaption {
        font-size: 11px !important;
    }

    /* Fonte menor na grade para caberem 3 dígitos */
    div.grade-depositos div[data-testid="stButton"] > button {
        font-size: clamp(6px, 1.8vw, 10px) !important;
        border-width: 1px !important;
    }
}
</style>
""", unsafe_allow_html=True)

total_marcados = len(st.session_state.marcados)
soma_total = sum(st.session_state.marcados)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Depósitos concluídos", f"{total_marcados} / 140")
c2.metric("Faltam", f"{140 - total_marcados}")
c3.metric("Somatória total", f"R$ {soma_total:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
c4.metric("Progresso", f"{(total_marcados / 140) * 100:.1f}%")

st.progress(total_marcados / 140)

if st.session_state.marcados:
    lista = sorted(st.session_state.marcados)
    #st.write("**Números depositados:**", ", ".join(map(str, lista)))
    st.success(f"💰 **Total depositado: R$ {soma_total:,.2f}**".replace(",", "X").replace(".", ",").replace("X", "."))
else:
    st.info("Nenhum depósito marcado ainda. Clique nos números conforme for depositando.")

st.divider()

st.markdown('<div class="grade-depositos">', unsafe_allow_html=True)
for linha in range(14):
    cols = st.columns(10, gap="small")
    for col_idx in range(10):
        numero = linha * 10 + col_idx + 1
        marcado = numero in st.session_state.marcados
        with cols[col_idx]:
            if st.button(str(numero), key=f"btn_{numero}", type="primary" if marcado else "secondary", width="stretch"):
                if marcado:
                    st.session_state.marcados.remove(numero)
                    remover_marcado(numero)
                else:
                    st.session_state.marcados.add(numero)
                    salvar_marcado(numero)
                st.rerun()
st.markdown('</div>', unsafe_allow_html=True)

st.divider()
col_vazia, col_limpar = st.columns([4, 1])
with col_limpar:
    confirmar = st.checkbox("Confirmar limpeza", key="confirmar_limpar")
    if st.button("🗑️ Limpar todos os depósitos", disabled=not confirmar, width="stretch"):
        limpar_todos()
        st.rerun()
