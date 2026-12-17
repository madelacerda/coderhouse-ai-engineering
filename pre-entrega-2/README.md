# Pre-entrega 2 · Extractor de información técnica

Pre-entrega 2 · Coderhouse. Un pipeline con **LangChain (LCEL)** que recibe un texto técnico suelto
(un log de error, una descripción de arquitectura, un mensaje de un compañero) y devuelve la
información importante **ordenada y validada con Pydantic**.

## Qué hace

```
texto → prompt → modelo (con el formulario) → AnalisisTecnico
```

Entra un texto libre y sale un `AnalisisTecnico` con estos 3 campos:

| Campo | Tipo | Regla |
|---|---|---|
| `tecnologias` | lista de textos | No puede estar vacía |
| `nivel_de_criticidad` | texto | Solo `baja`, `media` o `alta` |
| `resumen_tecnico` | texto | Una o dos oraciones (no puede estar vacío) |

El modelo no responde texto libre: con `with_structured_output` completa directamente el formulario.
Si lo completa mal, Pydantic lo rechaza y la cadena reintenta.

## Estructura

| Archivo | Qué tiene |
|---|---|
| `schemas.py` | El formulario `AnalisisTecnico` (Pydantic) |
| `chain.py` | El `prompt`, el modelo (`crear_extractor()`), la cadena con reintentos (`crear_cadena()`) y la función principal `process_text()` |
| `main.py` | Un ejemplo que se puede correr: analiza un log de error e imprime el JSON |
| `config.py` | Lee el `.env` (proveedor, keys y modelos) |
| `tests/test_chain.py` | Los 3 tests, con modelos falsos |
| `pytest.ini` | Le dice a pytest dónde están el código y los tests |

Cómo se construyó: `SPEC.md` dice **qué** hace el programa y `PLAN.md` **en qué orden** se armó (8 pasos).
Cada paso tiene su spec en `specs/` con criterios de aceptación, aprobada antes de programar. Las reglas para el agente de IA están en `AGENTS.md`.

## Instalación

Requiere **Python 3.12**.

```powershell
# Crear el entorno virtual, activarlo e instalar las librerías
python -m venv .venv
.\.venv\Scripts\Activate.ps1        # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

## Configuración

```powershell
# Copiar el ejemplo de configuración como .env
copy .env.example .env               # Linux/macOS: cp .env.example .env
```

Después abrí `.env` y elegí el proveedor en `LLM_PROVIDER`:

| `LLM_PROVIDER` | Qué usa | ¿Necesita key? |
|---|---|---|
| `mock` | Un modelo falso que siempre responde lo mismo | No: es gratis y anda sin internet |
| `openai` | `ChatOpenAI` con el modelo de `OPENAI_MODEL` | Sí, `OPENAI_API_KEY` (gasta tokens) |
| `anthropic` | `ChatAnthropic` con el modelo de `ANTHROPIC_MODEL` | Sí, `ANTHROPIC_API_KEY` (gasta tokens) |

> ⚠️ El `.env.example` trae `LLM_PROVIDER=openai`. **Para probar gratis, cambialo a `mock`.**

| Otra variable | Para qué |
|---|---|
| `OPENAI_MODEL` / `ANTHROPIC_MODEL` | El modelo de cada proveedor (por defecto `gpt-6-luna` y `claude-haiku-5-5`) |
| `REQUEST_TIMEOUT` | Segundos máximos por llamada al modelo (por defecto `30`) |
| `MAX_RETRIES` | No se usa en esta entrega: los reintentos son fijos (3) en `crear_cadena()` |

El archivo `.env` está en `.gitignore`: tus keys nunca se suben al repositorio.

## Ejecución

```powershell
# Analizar el log de error de ejemplo
python main.py
```

Salida con `LLM_PROVIDER=mock`:

```
INFO: ✅ Análisis listo: 3 tecnologías, criticidad alta.
{
  "tecnologias": [
    "FastAPI",
    "Redis",
    "PostgreSQL"
  ],
  "nivel_de_criticidad": "alta",
  "resumen_tecnico": "API con caché en Redis y base PostgreSQL; se cae con muchas conexiones."
}
```

Con `openai` o `anthropic` la forma es la misma, pero el contenido lo escribe el modelo a partir del texto.

## Qué pasa si algo falla

| Situación | Qué hace el programa |
|---|---|
| El modelo completa mal el formulario | Reintenta hasta **3 veces** en total (`.with_retry()`) |
| Sigue fallando después de 3 intentos | Muestra un error en el log y devuelve `None` |
| API key inválida, sin crédito, sin internet o `LLM_PROVIDER` inválido | Muestra un error en el log y devuelve `None` (no reintenta: volver a probar no lo arregla) |

Ejemplo con un `LLM_PROVIDER` que no existe:

```
ERROR: ❌ No se pudo analizar el texto: ValueError: LLM_PROVIDER='gemini' no es válido. Usá openai, anthropic o mock.
No se pudo analizar el texto. Mirá el error en el log de arriba.
```

## Tests

```powershell
# Correr los 3 tests
python -m pytest -v
```

| Test | Qué verifica |
|---|---|
| `test_devuelve_un_analisis_valido` | Con el modelo falso, devuelve un `AnalisisTecnico` con al menos una tecnología |
| `test_reintenta_si_el_formulario_viene_mal` | Si el modelo responde mal la 1ª vez y bien la 2ª, reintenta y devuelve el resultado (2 llamadas) |
| `test_si_siempre_falla_devuelve_none` | Si el modelo responde siempre mal, devuelve `None` sin romper el programa (3 llamadas) |

Los tests le pasan un modelo falso a `crear_cadena()`: no necesitan keys ni internet, no gastan tokens
y dan lo mismo sea cual sea tu `.env`.

## Uso desde código

```python
# process_text es async: se llama con await (como en JS)
from chain import process_text

resultado = await process_text("Redis no responde y la API devuelve 503")
if resultado is not None:
    print(resultado.nivel_de_criticidad)   # "alta"
    print(resultado.model_dump_json())     # el formulario como JSON
```

## Autor

Matías de la Cerda · Coderhouse
