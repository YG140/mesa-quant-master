from core.database import get_session
from core.models import Carteira
from providers.yahoo import YahooProvider


class CarteiraService:

    @staticmethod
    def adicionar(
        ticker,
        quantidade,
        preco_medio,
        data_compra=None
    ):

        db = get_session()

        ativo = Carteira(
            ticker=ticker.upper(),
            quantidade=quantidade,
            preco_medio=preco_medio,
            data_compra=data_compra
        )

        db.add(ativo)

        db.commit()

        db.close()

    @staticmethod
    def listar():

        db = get_session()

        ativos = db.query(Carteira).all()

        db.close()

        return ativos

    @staticmethod
    def listar_com_cotacao():

        ativos = CarteiraService.listar()

        resultado = []

        for ativo in ativos:

            preco_atual = YahooProvider.obter_preco(
                ativo.ticker
            )

            if preco_atual is None:
                preco_atual = 0

            patrimonio = preco_atual * ativo.quantidade

            custo = ativo.preco_medio * ativo.quantidade

            lucro = patrimonio - custo

            resultado.append({

                "ID": ativo.id,

                "Ticker": ativo.ticker,

                "Quantidade": ativo.quantidade,

                "Preço Médio": round(ativo.preco_medio,2),

                "Cotação": round(preco_atual,2),

                "Patrimônio": round(patrimonio,2),

                "Lucro": round(lucro,2)

            })

        return resultado

    @staticmethod
    def excluir(id):

        db = get_session()

        ativo = db.query(Carteira).filter(
            Carteira.id == id
        ).first()

        if ativo:

            db.delete(ativo)

            db.commit()

        db.close()