# spec-07 · Los tests (`tests/` y `pytest.ini`, nuevos)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 7 · **Archivos que toca:** `tests/__init__.py`, `tests/test_chain.py`, `pytest.ini` (nuevos)

## Qué se hace

Se escriben los 3 tests de la sección "Casos de prueba" de `SPEC.md`, con pytest.
Todos usan **modelos falsos** que se le pasan a `crear_cadena(extractor)` (como inyectar un mock en Jest): nunca llaman a una API ni gastan tokens, y dan lo mismo sin importar qué diga tu `.env`.

## Nombres que se usan

- `tests/test_chain.py` → `test_devuelve_un_analisis_valido` (caso 1), `test_reintenta_si_el_formulario_viene_mal` (caso 2), `test_si_siempre_falla_devuelve_none` (caso 3).
- Ya existentes en `chain.py`: `crear_cadena(extractor)`, `process_text(texto, cadena)`, `extractor_falso(mensajes)`. En `schemas.py`: `AnalisisTecnico`.

## Criterios de aceptación

- [x] `tests/__init__.py` existe y está vacío (le dice a Python que `tests/` es una carpeta de código).
- [x] `pytest.ini` tiene `pythonpath = .` (para que los tests encuentren `chain.py` y `schemas.py`) y `testpaths = tests`.
- [x] **Caso 1** · `test_devuelve_un_analisis_valido`: con `RunnableLambda(extractor_falso)`, `process_text` devuelve un `AnalisisTecnico` con al menos una tecnología.
- [x] **Caso 2** · `test_reintenta_si_el_formulario_viene_mal`: un extractor falso que la 1ª vez completa mal el formulario (criticidad `"urgente"` → `ValidationError`) y la 2ª bien. `process_text` devuelve el `AnalisisTecnico` y el extractor se llamó **2 veces**.
- [x] **Caso 3** · `test_si_siempre_falla_devuelve_none`: un extractor falso que siempre completa mal. `process_text` devuelve `None` sin lanzar error, y el extractor se llamó **3 veces** (los 3 intentos).
- [x] Los tests son `def` comunes y corren el código async con `asyncio.run(...)` adentro (no hace falta instalar `pytest-asyncio`).
- [x] Ningún test llama a un modelo real: todos le pasan un extractor falso a `crear_cadena`.
- [x] La verificación del paso: `python -m pytest -v` → `3 passed`.
- [x] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`): docstring arriba del archivo (qué prueba y que no gasta tokens), docstring de una línea en cada test diciendo el caso de `SPEC.md` y un comentario que explique qué simula cada modelo falso y cómo se cuentan las llamadas.

## Fuera de este paso

- No se prueba con un modelo real ni se agregan tests que no estén en `SPEC.md` (ej.: proveedor inválido, key inválida).
- No se cambia `chain.py`, `schemas.py` ni `main.py`: si un test falla por un error del código, se avisa antes de tocarlo.
- No se escribe el README (paso 8).

## Commit sugerido

```bash
git add tests/ pytest.ini specs/spec-07.md PLAN.md
git commit -m "test: casos de prueba de la cadena con modelos falsos (spec-07)"
```

Tres tests, uno por caso de prueba de `SPEC.md`: el camino feliz, el reintento que salva un formulario mal completado y la falla permanente que devuelve `None`.
Usan modelos falsos inyectados en `crear_cadena` y cuentan las llamadas para comprobar los reintentos; no gastan tokens ni dependen del `.env`.
