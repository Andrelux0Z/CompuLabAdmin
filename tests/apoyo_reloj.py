"""Doble de prueba del puerto Reloj."""

from datetime import datetime

from compulab.dominio.compartido.excepciones import exigir_zona_horaria


class RelojFijo:
    """Devuelve siempre el mismo momento, para que las pruebas sean reproducibles."""

    def __init__(self, momento: datetime) -> None:
        exigir_zona_horaria(momento)
        self._momento = momento

    def ahora(self) -> datetime:
        return self._momento
