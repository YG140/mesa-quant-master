from sqlalchemy import Column
from sqlalchemy import Date
from sqlalchemy import Float
from sqlalchemy import Integer
from sqlalchemy import String

from core.database import Base


class Carteira(Base):

    __tablename__ = "carteira"

    id = Column(Integer, primary_key=True)

    ticker = Column(String(20), nullable=False)

    quantidade = Column(Float, nullable=False)

    preco_medio = Column(Float, nullable=False)

    data_compra = Column(Date)