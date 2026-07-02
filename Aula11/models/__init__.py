from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from .base import ModeloBase
from .cliente import Cliente
from .pedido import ItemPedido, Pedido
from .cinema import Filme, Sala, Sessao, Ingresso

__all__ = ["db", "ModeloBase", "Cliente", "Pedido", "ItemPedido", "Filme", "Sala", "Sessao", "Ingresso"]
