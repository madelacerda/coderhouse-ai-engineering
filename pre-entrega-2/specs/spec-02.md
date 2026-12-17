# spec-02 · El formulario (`schemas.py`)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 2 · **Archivos que toca:** `schemas.py` (se reemplaza todo el contenido)

## Qué se hace

Se reemplaza el contenido de `schemas.py` (los modelos de la pre-entrega 1) por un solo formulario: `AnalisisTecnico`.
Es la "forma" que tiene que tener la respuesta del modelo: Pydantic la valida y, si algo no cumple las reglas, da `ValidationError` (como un schema de Zod en JS).
Las descripciones de cada campo también le sirven al modelo: `with_structured_output` se las pasa para que sepa qué completar en cada uno.

## Nombres que se usan

- `schemas.py` → `AnalisisTecnico` (clase Pydantic) con los campos:
  - `tecnologias`: lista de textos (`list[str]`).
  - `nivel_de_criticidad`: texto, solo `"baja"`, `"media"` o `"alta"`.
  - `resumen_tecnico`: texto.

## Criterios de aceptación

- [x] `schemas.py` tiene **solo** `AnalisisTecnico`: ya no están `ChatMessage`, `ModelConfig` ni `ModelResponse`.
- [x] `tecnologias` no puede venir vacía: `AnalisisTecnico(tecnologias=[], nivel_de_criticidad="alta", resumen_tecnico="x")` da `ValidationError`.
- [x] `nivel_de_criticidad` solo acepta `baja`, `media` o `alta` (con `Literal`): cualquier otro valor da `ValidationError`.
- [x] `resumen_tecnico` no puede venir vacío (`""` da `ValidationError`).
- [x] Cada campo tiene una `description` corta en español (qué tiene que poner el modelo ahí; en `resumen_tecnico`, que sean una o dos oraciones).
- [x] Con datos correctos se crea sin errores: `AnalisisTecnico(tecnologias=["FastAPI", "Redis"], nivel_de_criticidad="alta", resumen_tecnico="La API se cae en horario pico.")`.
- [x] La verificación del paso: `python -c "from schemas import AnalisisTecnico; AnalisisTecnico(tecnologias=['Redis'], nivel_de_criticidad='urgente', resumen_tecnico='x')"` → termina con `ValidationError` y el mensaje menciona `nivel_de_criticidad`.
- [x] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`): docstring arriba del archivo (qué es y dónde entra en el flujo `texto → prompt → modelo → AnalisisTecnico`), docstring de la clase y un comentario al lado de cada regla que no se entienda sola (ej.: `min_length=1  # la lista no puede venir vacía`), mencionando que Pydantic ≈ Zod.

## Fuera de este paso

- No se crea `chain.py` ni se usa el formulario con un modelo (pasos 3 a 5).
- No se valida que el resumen tenga exactamente una o dos oraciones: eso se le pide al modelo en la `description` y en el prompt (paso 3).
- `main.py` sigue importando cosas de la pre-entrega 1 que ya no existen: se arregla en el paso 6.

## Commit sugerido

```bash
git add schemas.py specs/spec-02.md PLAN.md
git commit -m "feat: formulario AnalisisTecnico con validación Pydantic (spec-02)"
```

`schemas.py` deja los modelos de la pre-entrega 1 y pasa a tener solo `AnalisisTecnico`: tecnologías (lista no vacía), criticidad (baja, media o alta) y resumen.
Cada campo lleva una `description` que `with_structured_output` le pasa al modelo para que sepa qué completar.
