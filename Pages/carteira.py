import streamlit as st
import pandas as pd

from services.carteira_service import CarteiraService

st.set_page_config(
    page_title="Carteira",
    page_icon="💼",
    layout="wide"
)

st.title("💼 Carteira de Investimentos")

st.divider()

# ===============================
# Cadastro
# ===============================

with st.form("cadastro"):

    col1, col2, col3 = st.columns(3)

    ticker = col1.text_input("Ticker")

    quantidade = col2.number_input(
        "Quantidade",
        min_value=1.0,
        step=1.0
    )

    preco = col3.number_input(
        "Preço Médio",
        min_value=0.01,
        step=0.01,
        format="%.2f"
    )

    salvar = st.form_submit_button("Cadastrar")

if salvar:

    CarteiraService.adicionar(
        ticker=ticker,
        quantidade=quantidade,
        preco_medio=preco
    )

    st.success("Ativo cadastrado com sucesso!")

    st.rerun()

st.divider()

st.subheader("Minha Carteira")

dados = CarteiraService.listar_com_cotacao()

if not dados:

    st.info("Nenhum ativo cadastrado.")

else:

    df = pd.DataFrame(dados)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    patrimonio = df["Patrimônio"].sum()

    lucro = df["Lucro"].sum()

    st.divider()

    c1, c2 = st.columns(2)

    c1.metric(
        "Patrimônio Total",
        f"R$ {patrimonio:,.2f}"
    )

    c2.metric(
        "Lucro Total",
        f"R$ {lucro:,.2f}"
    )

    st.divider()

    st.subheader("Excluir Ativo")

    opcoes = {
        f'{linha["Ticker"]} (ID {linha["ID"]})': linha["ID"]
        for _, linha in df.iterrows()
    }

    selecionado = st.selectbox(
        "Escolha um ativo",
        list(opcoes.keys())
    )

    if st.button("Excluir"):

        CarteiraService.excluir(
            opcoes[selecionado]
        )

        st.success("Ativo removido!")

        st.rerun()