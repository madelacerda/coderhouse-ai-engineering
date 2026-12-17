# spec-03 · El prompt (`chain.py`, archivo nuevo)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 3 · **Archivos que toca:** `chain.py` (nuevo)

## Qué se hace

Se crea `chain.py` con la primera pieza de la cadena: el `prompt`, la plantilla del mensaje que le mandamos al modelo.
Tiene dos mensajes: uno *system* con las instrucciones (qué extraer y cómo decidir la criticidad) y uno *human* con el hueco `{texto}`, que se completa al llamar a la cadena (como `${texto}` en un template literal de JS).

## Nombres que se usan

- `chain.py` → `prompt`: un `ChatPromptTemplate`. Recibe `{"texto": "..."}` → devuelve los mensajes para el modelo.

## Criterios de aceptación

- [x] `chain.py` existe y define `prompt` con `ChatPromptTemplate.from_messages(...)`, con exactamente 2 mensajes: primero `system`, después `human`.
- [x] El único hueco del prompt es `{texto}` (`prompt.input_variables == ["texto"]`). Las instrucciones no tienen otras llaves `{ }`, porque LangChain las tomaría como huecos.
- [x] El mensaje *system* le pide al modelo, en español simple:
  - listar las tecnologías que aparecen en el texto, sin inventar otras;
  - elegir la criticidad con una regla clara: **alta** si algo está caído o falla en producción, **media** si anda mal o lento pero funciona, **baja** si es una consulta, una mejora o información;
  - escribir el resumen en una o dos oraciones, en español.
- [x] El mensaje *human* es solo el hueco del texto a analizar (por ejemplo: `Texto a analizar:\n{texto}`).
- [x] La verificación del paso: `python -c "from chain import prompt; print(prompt.invoke({'texto': 'Redis no responde'}).to_string())"` → muestra los 2 mensajes (`System: ...` y `Human: ...`), y el *human* incluye `Redis no responde`.
- [x] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`): docstring arriba del archivo con el flujo `texto → prompt → modelo → AnalisisTecnico` y un comentario `# 1) PROMPT: ...` arriba del prompt, que explique el hueco `{texto}` comparándolo con `${texto}` de JS.

## Fuera de este paso

- No se crea el modelo ni `crear_extractor()` / `extractor_falso()` (paso 4).
- No se arma la cadena ni `crear_cadena()` / `process_text()` (paso 5).
- No se usa todavía `AnalisisTecnico` en `chain.py`: el formulario se conecta al modelo en el paso 4.

## Commit sugerido

```bash
git add chain.py specs/spec-03.md PLAN.md
git commit -m "feat: prompt del extractor en chain.py (spec-03)"
```

Se crea `chain.py` con la primera pieza de la cadena: un `ChatPromptTemplate` con las instrucciones (system) y el hueco `{texto}` (human).
Las instrucciones fijan la regla de criticidad (alta, media, baja) y piden un resumen de una o dos oraciones.
