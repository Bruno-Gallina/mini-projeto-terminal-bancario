"""Modelos do Banco Terminal."""

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from enum import Enum

from utilitarios import ZERO


class TipoConta(Enum):
    CORRENTE = "Corrente"
    POUPANCA = "Poupança"

    @property
    def limite(self) -> Decimal:
        return Decimal("500.00") if self is TipoConta.CORRENTE else ZERO


@dataclass(frozen=True)
class Titular:
    nome: str
    cpf: str


@dataclass(frozen=True)
class Conta:
    numero: int
    titular: Titular
    tipo: TipoConta


@dataclass(frozen=True)
class Lancamento:
    data: datetime
    valor: Decimal
    origem: int | None
    destino: int | None
