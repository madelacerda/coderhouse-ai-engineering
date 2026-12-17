"""Ejemplo que se puede correr: analiza un log de error e imprime el resultado como JSON.

Correr:  python main.py
Con LLM_PROVIDER=mock en el .env es gratis. Con openai o anthropic llama a la API de verdad (gasta tokens).
"""

import asyncio
import sys

from chain import process_text

# En Windows la consola puede no ser UTF-8 y romperse al imprimir tildes o emojis.
# stdout es donde escribe print; stderr, donde escriben los logs.
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

# El texto de ejemplo: un log de error como los que llegan en un día malo
LOG_DE_EJEMPLO = """ERROR 503 en /api/pedidos: la API en FastAPI no responde en horario pico.
Redis devuelve timeouts y PostgreSQL llegó al máximo de conexiones."""


async def main():
    """No recibe nada: analiza el log de ejemplo e imprime el resultado como JSON."""
    resultado = await process_text(LOG_DE_EJEMPLO)

    # process_text devuelve None si algo falló: el motivo ya quedó en el log de arriba
    if resultado is None:
        print("No se pudo analizar el texto. Mirá el error en el log de arriba.")
        return

    # model_dump_json convierte el formulario en JSON (como JSON.stringify en JS)
    print(resultado.model_dump_json(indent=2))  # indent=2: con sangría, fácil de leer


# Solo corre si ejecutás "python main.py" (no si otro archivo lo importa)
if __name__ == "__main__":
    asyncio.run(main())  # arranca el event loop y ejecuta main()
