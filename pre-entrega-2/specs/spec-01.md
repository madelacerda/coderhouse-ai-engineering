# spec-01 · Preparar la carpeta (a partir de la pre-entrega 1)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 1 · **Archivos que toca:** `base.py`, `cliente_openai.py`, `cliente_anthropic.py`, `cliente_mock.py`, `manager.py`, `tests/test_cliente.py` (se borran) · `requirements.txt`, `.gitignore` (se modifican) · `.venv/` (se crea)

## Qué se hace

Se limpia la carpeta copiada de la pre-entrega 1: se borran los clientes que escribimos a mano, porque LangChain ya trae `ChatOpenAI`, `ChatAnthropic` y `.with_retry()`.
Se deja `requirements.txt` con las librerías que pide esta pre-entrega y se crea el entorno virtual en esta carpeta.
Así el paso 2 arranca con una carpeta limpia y las librerías instaladas.

## Nombres que se usan

- `config.py` → `settings` (con `settings.llm_provider`): **no se toca**, se usa para verificar.
- Ninguna función ni archivo nuevo en este paso.

## Criterios de aceptación

- [x] Ya no existen `base.py`, `cliente_openai.py`, `cliente_anthropic.py`, `cliente_mock.py` ni `manager.py` (`manager.py` es nuestra versión de la `fabrica.py` de la clase).
- [x] Ya no existe `tests/test_cliente.py` (probaba los clientes borrados; en el paso 7 se crea `tests/test_chain.py`). La carpeta `tests/` puede quedar vacía.
- [x] `config.py`, `schemas.py`, `main.py`, `README.md`, `.env` y `.env.example` siguen ahí, **sin cambios** (`schemas.py`, `main.py` y `README.md` se reemplazan en los pasos 2, 6 y 8).
- [x] `requirements.txt` se reemplaza por una lista simple en UTF-8, una librería por línea, sin versiones fijas: `pydantic`, `pydantic-settings`, `langchain-core`, `langchain-openai`, `langchain-anthropic`, `pytest`. (El de la pre-entrega 1 era un `pip freeze` guardado en UTF-16: `pip` no lo lee bien.)
- [x] `.gitignore` tiene una línea nueva: `.pytest_cache/`.
- [x] Existe `.venv/` creado en esta carpeta (`python -m venv .venv`) y las librerías se instalan sin errores con `pip install -r requirements.txt`.
- [x] La verificación del paso: `python -c "from config import settings; print(settings.llm_provider)"` (con el `.venv` activo) → muestra el proveedor del `.env` (`mock`, `openai` o `anthropic`), sin errores.
- [x] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`). En este paso no se escribe código Python: no aplica.

## Fuera de este paso

- No se toca el contenido de `schemas.py` (paso 2), `main.py` (paso 6) ni `README.md` (paso 8).
- No se crea `chain.py` (pasos 3 a 5) ni `tests/test_chain.py`, `tests/__init__.py` o `pytest.ini` (paso 7).
- No se cambia el `.env` ni `.env.example`.

## Commit sugerido

```bash
git add requirements.txt .gitignore specs/spec-01.md PLAN.md   # los archivos borrados ya están en staging (se borraron con git rm)
git commit -m "chore: preparar la carpeta de la pre-entrega 2 (spec-01)"
```

Se borran los clientes hechos a mano de la pre-entrega 1 (`base.py`, `cliente_*.py`, `manager.py`) y sus tests, porque LangChain ya trae los modelos y los reintentos.
`requirements.txt` pasa a ser una lista simple en UTF-8 con LangChain y pytest, y `.gitignore` ignora `.pytest_cache/`.
