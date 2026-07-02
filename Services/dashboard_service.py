from services.carteira_service import CarteiraService


class DashboardService:

    @staticmethod
    def indicadores():

        dados = CarteiraService.listar_com_cotacao()

        if not dados:

            return {
                "patrimonio": 0,
                "lucro": 0,
                "investido": 0,
                "rentabilidade": 0,
                "ativos": 0
            }

        patrimonio = sum(item["Patrimônio"] for item in dados)
        lucro = sum(item["Lucro"] for item in dados)
        investido = sum(
            item["Quantidade"] * item["Preço Médio"]
            for item in dados
        )

        rentabilidade = 0

        if investido > 0:
            rentabilidade = (lucro / investido) * 100

        return {
            "patrimonio": round(patrimonio, 2),
            "lucro": round(lucro, 2),
            "investido": round(investido, 2),
            "rentabilidade": round(rentabilidade, 2),
            "ativos": len(dados)
        }