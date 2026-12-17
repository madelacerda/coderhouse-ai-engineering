"""La cadena que analiza un texto técnico.

Flujo: texto → prompt → modelo → AnalisisTecnico
Este archivo arma cada pieza de la cadena. Por ahora tiene el prompt.
"""

from langchain_core.prompts import ChatPromptTemplate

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
