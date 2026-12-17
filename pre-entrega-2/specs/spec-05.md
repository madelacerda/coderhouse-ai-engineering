# spec-05 · La cadena y los reintentos (`chain.py`)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 5 · **Archivos que toca:** `chain.py`

## Qué se hace

Se juntan las piezas: `crear_cadena()` arma `prompt | extractor`, con reintentos si el modelo completa mal el formulario.
`process_text()` es la función principal: recibe un texto, corre la cadena con `await` y devuelve el `AnalisisTecnico`.
Si algo falla (formulario mal completado 3 veces, key inválida, sin internet), escribe un error en el log y devuelve `None`: el programa no se cae.

## Nombres que se usan

- `chain.py` → `crear_cadena(extractor=None)`: recibe un extractor opcional (los tests pasan uno falso; si no viene, usa `crear_extractor()`) → devuelve la cadena `prompt | extractor.with_retry(...)`.
- `chain.py` → `async process_text(texto, cadena=None)`: recibe un texto y una cadena opcional (si no viene, usa `crear_cadena()`) → devuelve un `AnalisisTecnico` o `None` si falla.
- Ya existentes: `prompt` (paso 3), `crear_extractor()` (paso 4), `AnalisisTecnico` (paso 2).

## Criterios de aceptación

- [x] `crear_cadena(extractor=None)` devuelve `prompt | extractor.with_retry(...)`. Si no le pasan extractor, usa `crear_extractor()`.
- [x] `with_retry` hace **hasta 3 intentos en total** (`stop_after_attempt=3`) y reintenta **solo si el formulario vino mal**: `ValidationError` de Pydantic o `OutputParserException` de LangChain. Otros errores (ej.: key inválida) no se reintentan, porque volver a probar no los arregla.
- [x] Entre intentos no se espera (`wait_exponential_jitter=False`): el modelo no está saturado, solo completó mal; así los tests también son rápidos.
- [x] `process_text(texto, cadena=None)` es `async`, usa `await cadena.ainvoke({"texto": texto})` y, si no le pasan cadena, usa `crear_cadena()`.
- [x] Si sale bien, escribe un log de éxito (nivel INFO) con la cantidad de tecnologías y la criticidad, y devuelve el `AnalisisTecnico`.
- [x] Si falla cualquier cosa (incluido armar la cadena, por ejemplo un `LLM_PROVIDER` inválido), escribe un log de error (nivel ERROR) con el tipo de error y su mensaje, y devuelve `None` sin lanzar la excepción.
- [x] Los logs se ven en la consola: `chain.py` usa `logging` (no `print`) y lo configura con `logging.basicConfig(level=logging.INFO, ...)` con un formato corto.
- [x] Prueba rápida con extractores falsos (los tests formales son del paso 7): uno que completa mal la primera vez y bien la segunda → `process_text` devuelve el resultado; uno que siempre completa mal → se llama exactamente 3 veces y `process_text` devuelve `None`.
- [x] La verificación del paso: `python -c "import asyncio; from chain import process_text; print(asyncio.run(process_text('Redis no responde')))"` (con `LLM_PROVIDER=mock`) → muestra el log de éxito y un `AnalisisTecnico`.
- [x] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`): `# 4) CADENA Y REINTENTOS` y `# 5) FUNCIÓN PRINCIPAL`, un docstring de una línea por función, un comentario arriba del `try/except` y otro que explique el `|` (lo que sale de una pieza entra en la siguiente), qué es un reintento y que `async`/`await` funcionan igual que en JS. El docstring de arriba del archivo se actualiza para nombrar las piezas nuevas.

## Fuera de este paso

- No se cambia `main.py` (paso 6) ni se escriben los tests formales (paso 7).
- No se agregan *fallbacks* a otro proveedor ni reintentos con espera: no los pide la spec.
- No se llama al modelo real.

## Commit sugerido

```bash
git add chain.py specs/spec-05.md PLAN.md
git commit -m "feat: cadena con reintentos y process_text async con logs (spec-05)"
```

`crear_cadena()` une `prompt | extractor` y reintenta hasta 3 veces solo si el formulario vino mal (`ValidationError` u `OutputParserException`).
`process_text()` corre la cadena con `await`, escribe un log de éxito o de error y devuelve `None` si algo falla, sin romper el programa.
