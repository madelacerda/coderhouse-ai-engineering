# spec-04 · El modelo (`chain.py`)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 4 · **Archivos que toca:** `chain.py`

## Qué se hace

Se agrega a `chain.py` la segunda pieza de la cadena: el **extractor**, un modelo que en vez de responder texto libre completa el formulario `AnalisisTecnico`.
`crear_extractor()` elige el modelo según `LLM_PROVIDER` del `.env`: OpenAI o Anthropic con `with_structured_output(AnalisisTecnico)`, o un modelo falso para `mock`.
El falso (`extractor_falso`) devuelve siempre el mismo resultado: sirve para probar gratis, sin key ni internet (como el `MockClient` de la pre-entrega 1).

## Nombres que se usan

- `chain.py` → `extractor_falso(mensajes)`: recibe los mensajes (los ignora) → devuelve siempre el mismo `AnalisisTecnico`.
- `chain.py` → `crear_extractor()`: no recibe nada → devuelve un modelo que responde un `AnalisisTecnico`.
- `schemas.py` → `AnalisisTecnico` (paso 2). `config.py` → `settings` (`llm_provider`, `openai_api_key`, `openai_model`, `anthropic_api_key`, `anthropic_model`, `request_timeout`).

## Criterios de aceptación

- [x] `extractor_falso(mensajes)` devuelve siempre el mismo `AnalisisTecnico` válido (por ejemplo, el del ejemplo de `SPEC.md`: FastAPI, Redis y PostgreSQL, criticidad `alta`), sin importar qué mensajes reciba.
- [x] Con `LLM_PROVIDER=mock`, `crear_extractor()` devuelve `RunnableLambda(extractor_falso)`.
- [x] Con `LLM_PROVIDER=openai`, devuelve `ChatOpenAI(...).with_structured_output(AnalisisTecnico)`, y con `anthropic`, `ChatAnthropic(...).with_structured_output(AnalisisTecnico)`.
- [x] El modelo y la key se leen de `settings` (`config.py`), nunca escritos en el código. También se usa `settings.request_timeout` como tiempo máximo por llamada.
- [x] No se manda `temperature`: los modelos nuevos de OpenAI solo aceptan el valor por defecto (el mismo arreglo que hizo el profesor en la clase).
- [x] Si `LLM_PROVIDER` tiene otro valor (ej.: `gemini`), `crear_extractor()` lanza un `ValueError` con un mensaje claro que dice qué valores se aceptan.
- [x] Armar el extractor de OpenAI o Anthropic **no** llama al modelo ni gasta tokens: `LLM_PROVIDER=openai python -c "from chain import crear_extractor; print(type(crear_extractor()).__name__)"` funciona sin conexión a la API (lo mismo con `anthropic`).
- [x] La verificación del paso: `python -c "from chain import crear_extractor; print(crear_extractor().invoke('hola'))"` (con `LLM_PROVIDER=mock`) → muestra un `AnalisisTecnico`.
- [x] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`): `# 2) MODELO FALSO` y `# 3) MODELO` (numerados después del `# 1) PROMPT`), un docstring de una línea por función, un comentario arriba del `if` que elige el proveedor y otro que explique qué hace `with_structured_output` (el modelo completa el formulario en vez de responder texto libre) y qué es `RunnableLambda` (convierte una función común en una pieza de la cadena).

## Fuera de este paso

- No se arma la cadena `prompt | extractor` ni los reintentos (`crear_cadena()`, paso 5).
- No se crea `process_text()` ni se manejan errores de la API (paso 5).
- No se llama al modelo real: la prueba con OpenAI o Anthropic de verdad se hace con `main.py` (paso 6), si tu `.env` tiene key.

## Commit sugerido

```bash
git add chain.py specs/spec-04.md PLAN.md
git commit -m "feat: crear_extractor y extractor_falso según LLM_PROVIDER (spec-04)"
```

`crear_extractor()` elige el modelo según `LLM_PROVIDER`: OpenAI o Anthropic con `with_structured_output(AnalisisTecnico)`, o `RunnableLambda(extractor_falso)` para `mock`.
Las keys, el modelo y el timeout salen del `.env`; no se manda `temperature` y un proveedor desconocido da un `ValueError` claro.
