import sqlite3
from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Tabela de Depósitos 1-140", layout="wide")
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

st.markdown("""
<style>
div.grade-depositos div[data-testid="stButton"] > button {
    width: 100% !important;
    aspect-ratio: 1 / 1;
    padding: 0 !important;
    font-size: 13px;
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
    st.write("**Números depositados:**", ", ".join(map(str, lista)))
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