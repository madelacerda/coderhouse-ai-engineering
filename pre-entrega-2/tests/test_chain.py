"""Tests de la cadena: los 3 casos de prueba de SPEC.md.

Todos usan modelos falsos que se le pasan a crear_cadena (como inyectar un mock en Jest):
nunca llaman a una API, no gastan tokens y dan lo mismo sin importar el .env.
Se corren con:  python -m pytest -v
"""

import asyncio

from langchain_core.runnables import RunnableLambda  # convierte una función común en una pieza de la cadena

from chain import crear_cadena, extractor_falso, process_text
from schemas import AnalisisTecnico


# AYUDANTE: arma un modelo falso que completa mal el formulario las primeras "veces_que_falla" llamadas.
# Guarda cada llamada en una lista, para que el test pueda contar cuántos intentos hubo.
def crear_extractor_que_falla(veces_que_falla):
    """Recibe cuántas veces falla y devuelve (el modelo falso, la lista de llamadas)."""
    llamadas = []

    def extractor(mensajes):
        llamadas.append(mensajes)  # anotamos el intento
        if len(llamadas) <= veces_que_falla:
            # "urgente" no es una criticidad válida: Pydantic lanza ValidationError,
            # igual que si el modelo real completara mal el formulario
            return AnalisisTecnico(
                tecnologias=["Redis"], nivel_de_criticidad="urgente", resumen_tecnico="x"
            )
        return extractor_falso(mensajes)  # a partir de acá responde bien

    return RunnableLambda(extractor), llamadas


# CASO 1: el camino feliz
def test_devuelve_un_analisis_valido():
    """Caso 1 de SPEC.md: con el modelo falso, devuelve un AnalisisTecnico con al menos una tecnología."""
    cadena = crear_cadena(RunnableLambda(extractor_falso))

    # asyncio.run ejecuta la función async desde un test común
    resultado = asyncio.run(process_text("Redis no responde", cadena))

    assert isinstance(resultado, AnalisisTecnico)
    assert len(resultado.tecnologias) >= 1


# CASO 2: falla una vez y el reintento lo salva
def test_reintenta_si_el_formulario_viene_mal():
    """Caso 2 de SPEC.md: si el modelo responde mal la primera vez y bien la segunda, reintenta y devuelve el resultado."""
    extractor, llamadas = crear_extractor_que_falla(veces_que_falla=1)
    cadena = crear_cadena(extractor)

    resultado = asyncio.run(process_text("Redis no responde", cadena))

    assert isinstance(resultado, AnalisisTecnico)
    assert len(llamadas) == 2  # 1 intento malo + 1 bueno


# CASO 3: falla siempre y el programa no se rompe
def test_si_siempre_falla_devuelve_none():
    """Caso 3 de SPEC.md: si el modelo responde siempre mal, devuelve None sin romper el programa."""
    extractor, llamadas = crear_extractor_que_falla(veces_que_falla=99)
    cadena = crear_cadena(extractor)

    resultado = asyncio.run(process_text("Redis no responde", cadena))

    assert resultado is None
    assert len(llamadas) == 3  # los 3 intentos de with_retry
