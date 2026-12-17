# Pre-entrega 2 · trabajo con Claude Code

Las reglas del proyecto están en @AGENTS.md: seguilas siempre. Qué hay que hacer está en `SPEC.md` y en qué orden en `PLAN.md`.

## Cómo se trabaja acá

- El que revisa y aprueba las specs (lo que `AGENTS.md` llama "el profesor") es **el alumno**, el usuario de esta sesión.
- Las skills de `.opencode/skills/` están copiadas en `.claude/skills/` y se llaman con `/` en vez de `@`:
  `/spec-paso N` → el alumno aprueba → `/spec-implement N` → el alumno hace el commit → siguiente paso. Al final, `/testear`.
- `/plan` de OpenCode acá se llama `/armar-plan`, porque Claude Code ya tiene un `/plan` propio. `SPEC.md` y `PLAN.md` ya vienen escritos en el kit: no hace falta correr `/spec` ni `/armar-plan`.
- Nunca hagas `git commit` ni `git push` en los pasos del plan: solo sugerilos.

## Diferencias entre esta pre-entrega 1 y la que supone `PLAN.md`

Esta carpeta salió de la pre-entrega 1 **del alumno**, que no es igual a la de la clase. En el **Paso 1** tené en cuenta:

- `manager.py` (`AsyncLLMManager`) cumple el papel de `fabrica.py`: se **borra** igual que `fabrica.py`.
- `tests/test_cliente.py` prueba los clientes viejos y deja de funcionar al borrarlos: se **borra** (en el Paso 7 se crea `tests/test_chain.py`).
- No hay `fabrica.py`, `fabrica_v1_*.py` ni `versiones/`.
- El `.venv` no se copió: hay que crearlo en esta carpeta (`python -m venv .venv`).
- `requirements.txt` es un `pip freeze` guardado en UTF-16. Se reemplaza por una lista simple en UTF-8 con lo que hace falta: `pydantic`, `pydantic-settings`, `langchain-core`, `langchain-openai`, `langchain-anthropic`, `pytest`.
