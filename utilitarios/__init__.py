"""Validação de entradas e conversão de valores monetários."""

import re
from decimal import Decimal


ZERO = Decimal("0.00")


class ErroBancario(ValueError):
    """Operação rejeitada por uma regra do simulador."""


def cpf_sem_mascara(cpf: str) -> str:
    cpf = cpf.strip()
    if not re.fullmatch(r"[0-9]{11}|[0-9]{3}\.[0-9]{3}\.[0-9]{3}-[0-9]{2}", cpf):
        raise ErroBancario("Informe um CPF com 11 dígitos.")
    return cpf.replace(".", "").replace("-", "")


def converter_valor(entrada: str | Decimal) -> Decimal:
    mensagem = "Informe um valor positivo com até duas casas decimais, como 25,50."
    if isinstance(entrada, str):
        texto = entrada.strip()
        if not re.fullmatch(r"[0-9]+(?:[,.][0-9]{1,2})?", texto):
            raise ErroBancario(mensagem)
        entrada = Decimal(texto.replace(",", "."))

    if not isinstance(entrada, Decimal) or not entrada.is_finite() or entrada <= ZERO:
        raise ErroBancario(mensagem)
    if entrada.as_tuple().exponent < -2:
        raise ErroBancario(mensagem)
    return entrada


def em_centavos(valor: Decimal) -> int:
    numerador, denominador = valor.as_integer_ratio()
    return numerador * 100 // denominador


def em_reais(centavos: int) -> Decimal:
    reais, fracao = divmod(abs(centavos), 100)
    sinal = "-" if centavos < 0 else ""
    return Decimal(f"{sinal}{reais}.{fracao:02d}")
