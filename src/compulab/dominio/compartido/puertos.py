"""Puertos que usan varios módulos del dominio."""

from typing import Protocol


class Notificador(Protocol):
    """Avisa a una persona o rol (por ejemplo, la coordinación de soporte)."""

    def notificar(self, destinatario: str, mensaje: str) -> None: ...
