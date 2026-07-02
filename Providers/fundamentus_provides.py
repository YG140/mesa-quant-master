import pandas as pd


class FundamentusProvider:

    @staticmethod
    def carregar_dados():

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