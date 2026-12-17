"""La cadena que analiza un texto técnico.

Flujo: texto → prompt → modelo → AnalisisTecnico
Este archivo arma cada pieza de la cadena: el prompt y el modelo.
"""

from langchain_anthropic import ChatAnthropic  # el modelo de Anthropic (Claude)
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda  # convierte una función común en una pieza de la cadena
from langchain_openai import ChatOpenAI  # el modelo de OpenAI (GPT)

from config import settings  # lee el .env: proveedor, keys y modelos
from schemas import AnalisisTecnico

# Las instrucciones para el modelo: qué extraer y cómo decidir la criticidad.
# Ojo: acá no puede haber llaves, porque LangChain las tomaría como huecos.
INSTRUCCIONES = """Sos un asistente que analiza textos técnicos (logs de error, descripciones de arquitectura, mensajes de un equipo).
Del texto que te pasen, sacá:

1. Las tecnologías que aparecen en el texto. No inventes otras.
2. El nivel de criticidad, con esta regla:
   - alta: algo está caído o falla en producción.
   - media: algo anda mal o lento, pero funciona.
   - baja: es una consulta, una mejora o información.
3. Un resumen técnico de una o dos oraciones, en español."""

# 1) PROMPT: arma los mensajes que le mandamos al modelo.
#    "system" lleva las instrucciones y "human" el texto a analizar.
#    {texto} es un hueco que se completa al llamar a la cadena (como `${texto}` en JS).
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", INSTRUCCIONES),
        ("human", "Texto a analizar:\n{texto}"),
    ]
)


# 2) MODELO FALSO: responde siempre lo mismo, gratis y sin key (como el MockClient de la pre-entrega 1).
#    Sirve para probar la cadena sin internet y para los tests.
def extractor_falso(mensajes):
    """Recibe los mensajes del prompt (los ignora) y devuelve siempre el mismo AnalisisTecnico."""
    return AnalisisTecnico(
        tecnologias=["FastAPI", "Redis", "PostgreSQL"],
        nivel_de_criticidad="alta",
        resumen_tecnico="API con caché en Redis y base PostgreSQL; se cae con muchas conexiones.",
    )


# 3) MODELO: elige el modelo según LLM_PROVIDER del .env.
#    with_structured_output hace que el modelo complete el formulario AnalisisTecnico
#    en vez de responder texto libre. No mandamos temperature: los modelos nuevos solo aceptan la de fábrica.
def crear_extractor():
    """No recibe nada y devuelve un modelo que responde un AnalisisTecnico."""
    proveedor = settings.llm_provider

    # mock: la función falsa, convertida en pieza de la cadena con RunnableLambda
    if proveedor == "mock":
        return RunnableLambda(extractor_falso)

    if proveedor == "openai":
        modelo = ChatOpenAI(
            model=settings.openai_model,
            api_key=settings.openai_api_key,  # la key sale del .env, nunca del código
            timeout=settings.request_timeout,  # segundos máximos por llamada
        )
        return modelo.with_structured_output(AnalisisTecnico)

    if proveedor == "anthropic":
        modelo = ChatAnthropic(
            model=settings.anthropic_model,
            api_key=settings.anthropic_api_key,
            timeout=settings.request_timeout,
        )
        return modelo.with_structured_output(AnalisisTecnico)

    # Cualquier otro valor es un error de configuración: avisamos qué valores sirven
    raise ValueError(
        f"LLM_PROVIDER='{proveedor}' no es válido. Usá openai, anthropic o mock."
    )
