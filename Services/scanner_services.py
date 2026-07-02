import pandas as pd
from providers.fundamentus_provider import FundamentusProvider

class ScannerService:

    @staticmethod
    @staticmethod
def ativos():

    return FundamentusProvider.carregar_dados()

        dados = [

            {
                "Ticker": "BBAS3",
                "DY": 9.4,
                "PL": 4.2,
                "PVP": 0.81,
                "ROE": 21.3
            },

            {
                "Ticker": "TAEE11",
                "DY": 10.2,
                "PL": 8.1,
                "PVP": 1.09,
                "ROE": 18.4
            },

            {
                "Ticker": "ITSA4",
                "DY": 7.3,
                "PL": 9.8,
                "PVP": 1.20,
                "ROE": 16.2
            },

            {
                "Ticker": "CXSE3",
                "DY": 8.5,
                "PL": 7.4,
                "PVP": 1.30,
                "ROE": 27.8
            }

        ]

        return pd.DataFrame(dados)

    @staticmethod
    def calcular_score(df):

        score = []

        for _, ativo in df.iterrows():

            pontos = 0

            if ativo["DY"] >= 6:
                pontos += 25

            if ativo["PL"] <= 15:
                pontos += 25

            if ativo["PVP"] <= 1.5:
                pontos += 25

            if ativo["ROE"] >= 15:
                pontos += 25

            score.append(pontos)

        df["Score"] = score

        df = df.sort_values(
            "Score",
            ascending=False
        )

        return df