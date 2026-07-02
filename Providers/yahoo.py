import yfinance as yf


class YahooProvider:

    @staticmethod
    def obter_preco(ticker):

        if ".SA" not in ticker:
            ticker += ".SA"

        try:
            ativo = yf.Ticker(ticker)

            historico = ativo.history(period="5d")

            if historico.empty:
                return None

            return round(float(historico["Close"].iloc[-1]), 2)

        except Exception as erro:
            print(f"Erro ao buscar {ticker}: {erro}")
            return None