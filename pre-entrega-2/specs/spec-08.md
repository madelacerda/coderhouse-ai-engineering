# spec-08 · El README

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 8 · **Archivos que toca:** `README.md` (se reemplaza todo el contenido)

## Qué se hace

Se reemplaza el `README.md` (que todavía describía el cliente de la pre-entrega 1) por el de esta entrega.
Explica qué hace el extractor, cómo instalarlo, cómo correrlo y los tests, con un ejemplo de salida JSON, que es lo que pide la consigna.
Mantiene el estilo del README de la pre-entrega 1: español simple, secciones cortas y la sección "Autor" al final.

## Nombres que se usan

Los de la tabla "Nombres que hay que usar" de `PLAN.md`, tal cual: `AnalisisTecnico`, `crear_extractor()`, `crear_cadena()`, `process_text()`, `main.py` y los 3 tests.

## Criterios de aceptación

- [x] Título y una línea de qué es: "Pre-entrega 2 · Extractor de información técnica", un pipeline LCEL validado con Pydantic.
- [x] **Qué hace**: entra un texto técnico y sale un `AnalisisTecnico` con sus 3 campos y sus reglas (tabla), y el flujo `texto → prompt → modelo → AnalisisTecnico`.
- [x] **Estructura**: qué tiene cada archivo (`schemas.py`, `chain.py`, `main.py`, `config.py`, `tests/`, `pytest.ini`), y una línea sobre `SPEC.md`, `PLAN.md`, `specs/` y `AGENTS.md` (cómo se construyó: un paso por vez con specs aprobadas).
- [x] **Instalación**: los comandos para Windows (PowerShell), copiables: crear el `.venv`, activarlo e instalar con `pip install -r requirements.txt`.
- [x] **Configuración**: copiar `.env.example` a `.env`, y qué significa cada valor de `LLM_PROVIDER`. Aclara que para probar gratis hay que poner `LLM_PROVIDER=mock` (el `.env.example` trae `openai`) y que con `openai` o `anthropic` se necesita una key y se gastan tokens.
- [x] **Ejecución**: `python main.py` y un **ejemplo de salida JSON** (el que muestra `main.py` con `mock`), incluido el log de éxito.
- [x] **Qué pasa si algo falla**: la tabla de `SPEC.md` (reintenta hasta 3 veces si el formulario viene mal; si sigue fallando, o hay un error de key o de red, log de error y `None`).
- [x] **Tests**: `python -m pytest -v` → `3 passed`, con una línea por test y aclarando que usan modelos falsos (no gastan tokens).
- [x] **Uso desde código**: un ejemplo corto de `await process_text(texto)`.
- [x] **Autor**: "Matías de la Cerda · Coderhouse", igual que en la pre-entrega 1.
- [x] Todos los comandos y la salida del README son los reales: nada inventado.
- [x] La verificación del paso: seguir el README en una carpeta nueva (copia limpia del proyecto, sin `.venv` ni `.env`) → la instalación funciona, `python main.py` con `mock` muestra el JSON y `python -m pytest -v` da `3 passed`.
- [x] Comentarios en español simple (`AGENTS.md`): en un README esto significa que cada bloque de comandos tiene una línea que explica para qué es.

## Fuera de este paso

- No se cambia ningún archivo de código ni `.env.example`.
- No se documenta la pre-entrega 1: eso queda en `../pre-entrega-1/README.md`.
- No se prueba con un modelo real.

## Commit sugerido

```bash
git add README.md specs/spec-08.md PLAN.md
git commit -m "docs: README de la pre-entrega 2 con ejemplo de salida JSON (spec-08)"
```

El README deja de describir el cliente de la pre-entrega 1 y explica el extractor: qué hace, estructura, instalación, configuración, ejecución con ejemplo de salida JSON, errores, tests y uso desde código.
Se verificó siguiéndolo en una copia limpia del proyecto: la instalación funciona, `main.py` muestra el JSON y los tests dan `3 passed`.
