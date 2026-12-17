# spec-06 · El ejemplo (`main.py`)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 6 · **Archivos que toca:** `main.py` (se reemplaza todo el contenido)

## Qué se hace

Se reemplaza `main.py` (que todavía usaba los clientes borrados de la pre-entrega 1) por un ejemplo corto que se puede correr.
Analiza un log de error de ejemplo con `process_text()` e imprime el resultado como JSON. Es el "script de prueba" que pide la consigna.

## Nombres que se usan

- `main.py` → `async main()`: no recibe nada → analiza un log de ejemplo e imprime el JSON.
- Ya existente: `process_text(texto)` de `chain.py` (paso 5).

## Criterios de aceptación

- [x] `main.py` ya no importa nada de la pre-entrega 1 (`manager`, `cliente_*`, `ChatMessage`...): solo usa `process_text` de `chain.py`.
- [x] Tiene una constante con el log de ejemplo de `SPEC.md` (el `ERROR 503 en /api/pedidos` con FastAPI, Redis y PostgreSQL).
- [x] `async main()` llama a `await process_text(...)` con ese log.
- [x] Si el resultado es un `AnalisisTecnico`, lo imprime como JSON con sangría (`model_dump_json(indent=2)`), con los acentos tal cual (ej.: `caché`), sin convertirlos en códigos de escape.
- [x] Si el resultado es `None`, imprime un mensaje corto que dice que no se pudo analizar y que mires el error en el log de arriba (no se cae).
- [x] Se corre con `asyncio.run(main())` dentro de `if __name__ == "__main__":` (así importar `main.py` no lo ejecuta).
- [x] La verificación del paso: `python main.py` (con `LLM_PROVIDER=mock`) → muestra el log de éxito y el JSON con los 3 campos (`tecnologias`, `nivel_de_criticidad`, `resumen_tecnico`).
- [x] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`): docstring arriba del archivo (qué hace y cómo se corre), docstring de una línea en `main()`, comentario arriba del log de ejemplo, del `if` que revisa `None` y del `if __name__ == "__main__":` (explicando para qué sirve).

## Fuera de este paso

- No se prueba con un modelo real: con `LLM_PROVIDER=openai` o `anthropic` en tu `.env`, `python main.py` llama a la API de verdad y **gasta tokens**. Eso queda a tu decisión.
- No se escriben los tests (paso 7) ni el README (paso 8).
- No se lee el texto desde la terminal ni desde un archivo: el ejemplo es fijo (`SPEC.md` → fuera de alcance).

## Commit sugerido

```bash
git add main.py specs/spec-06.md PLAN.md
git commit -m "feat: main.py analiza un log de ejemplo e imprime el JSON (spec-06)"
```

`main.py` deja el ejemplo de la pre-entrega 1 y pasa a analizar el log de error de `SPEC.md` con `process_text()`, imprimiendo el resultado como JSON.
Si el análisis falla, avisa sin romperse; la consola se configura en UTF-8 para que acentos y emojis se vean bien en Windows.
