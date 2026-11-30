"""Puerto Reloj: el dominio pide la hora actual a través de él, nunca a datetime.now()."""

from datetime import datetime
from typing import Protocol


class Reloj(Protocol):
    """Fuente de la hora actual, siempre con zona horaria."""

    def ahora(self) -> datetime: ...
