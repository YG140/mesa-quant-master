import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from core.database import Base, engine
from core.logger import logger
from services.carteira_service import CarteiraService
from services.dashboard_service import DashboardService

Base.metadata.create_all(bind=engine)

st.set_page_config(
    page_title="Mesa Quant Master",
    page_icon="🛰️",
    layout="wide"
)

logger.info("Dashboard iniciado")

st.title("🛰️ Mesa Quant Master")

st.caption("Terminal Quantitativo")

indicadores = DashboardService.indicadores()

dados = CarteiraService.listar_com_cotacao()

df = pd.DataFrame(dados)

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "💰 Patrimônio",
    f'R$ {indicadores["patrimonio"]:,.2f}'
)

c2.metric(
    "📈 Lucro",
    f'R$ {indicadores["lucro"]:,.2f}'
)

c3.metric(
    "📊 Rentabilidade",
    f'{indicadores["rentabilidade"]:.2f}%'
)

c4.metric(
    "🏦 Ativos",
    indicadores["ativos"]
)

st.divider()

esquerda, direita = st.columns([2,1])

with esquerda:

    fig = px.pie(
        df,
        names="Ticker",
        values="Patrimônio",
        hole=.55
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with direita:

    st.subheader("🏆 Maiores posições")

    ranking = df.sort_values(
        "Patrimônio",
        ascending=False
    )

    st.dataframe(
        ranking[
            [
                "Ticker",
                "Patrimônio"
            ]
        ],
        hide_index=True,
        use_container_width=True
    )

st.divider()

fig2 = go.Figure()

fig2.add_bar(
    x=df["Ticker"],
    y=df["Patrimônio"]
)

fig2.update_layout(

    title="Patrimônio por Ativo",

    height=450

)

st.plotly_chart(
    fig2,
    use_container_width=True
)