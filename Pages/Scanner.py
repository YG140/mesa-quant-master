import streamlit as st
import pandas as pd

from services.scanner_service import ScannerService

st.set_page_config(
    page_title="Scanner Quant",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 Scanner Quant Master")

st.markdown("### Filtros")

col1, col2, col3, col4 = st.columns(4)

dy_min = col1.slider(
    "DY mínimo (%)",
    0.0,
    15.0,
    6.0
)

pl_max = col2.slider(
    "P/L máximo",
    1.0,
    30.0,
    15.0
)

pvp_max = col3.slider(
    "P/VP máximo",
    0.5,
    3.0,
    1.5
)

roe_min = col4.slider(
    "ROE mínimo (%)",
    0.0,
    30.0,
    15.0
)

st.divider()

if st.button("🚀 Executar Scanner"):

    df = ScannerService.carregar()

    df = df[
        (df["DY"] >= dy_min) &
        (df["PL"] <= pl_max) &
        (df["PVP"] <= pvp_max) &
        (df["ROE"] >= roe_min)
    ]

    if df.empty:

        st.warning("Nenhum ativo encontrado.")

    else:

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        melhor = df.iloc[0]

        st.success(
            f"🏆 Melhor oportunidade: {melhor['Ticker']} | Score {melhor['Score']}"
        )