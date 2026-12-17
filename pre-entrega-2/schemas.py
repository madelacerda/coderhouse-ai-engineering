"""El formulario que tiene que completar el modelo: AnalisisTecnico.

Está al final del flujo: texto → prompt → modelo → AnalisisTecnico.
Pydantic revisa los datos al crearlos (como un schema de Zod en JS): si algo no
cumple las reglas, lanza un ValidationError en vez de dejar pasar datos malos.
"""

from typing import Literal  # Literal: el valor tiene que ser uno de una lista fija

from pydantic import BaseModel, Field


class AnalisisTecnico(BaseModel):
    """La información importante de un texto técnico, ordenada y validada."""

    # Cada description le explica al modelo qué poner en ese campo:
    # with_structured_output se las manda junto con el formulario.

    # 1) TECNOLOGÍAS: los nombres que aparecen en el texto
    tecnologias: list[str] = Field(
        min_length=1,  # la lista no puede venir vacía
        description="Tecnologías mencionadas en el texto (ej.: FastAPI, Redis, PostgreSQL).",
    )

    # 2) CRITICIDAD: qué tan grave es el problema
    nivel_de_criticidad: Literal["baja", "media", "alta"] = Field(
        description="Qué tan grave es la situación: baja, media o alta.",
    )

    # 3) RESUMEN: lo esencial, corto
    resumen_tecnico: str = Field(
        min_length=1,  # el texto no puede venir vacío
        description="Resumen técnico de la situación en una o dos oraciones.",
    )
