# CompuLabAdmin

Sistema para administrar los laboratorios de cómputo de la Escuela de Computación del TEC: reclutamiento de asistentes, horario de turnos, reservas de máquinas y pago mensual.

Este repositorio contiene tres casos de uso completos (Asignar turno, Reservar máquina y Cerrar mes), sus pruebas y pantallas de demostración.

## Instalación y pruebas

Requiere Python 3.12 o superior. Desde la carpeta del proyecto:

```bash
python -m venv .venv
.venv\Scripts\activate        # en Linux o macOS: source .venv/bin/activate
pip install -e ".[dev]"
pytest                        # corre todas las pruebas
lint-imports                  # verifica la regla de capas
```

Para ver las pantallas de demostración, abrir `frontend/pantallas/index.html` en el navegador.

## Equipo

Alina Valeria Rodriguez Wong y Andrés Gabriel Padilla Robles
