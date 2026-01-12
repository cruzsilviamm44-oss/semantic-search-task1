# Motor de Búsqueda Semántica – Task 1

## Descripción
Esta solución implementa un buscador semántico que permite localizar, a partir de
una consulta de usuario, el texto más relevante dentro de un conjunto de documentos.
La búsqueda se basa en similitud semántica y no en coincidencias literales de palabras.

## Técnica utilizada
El sistema está basado en comparación vectorial.
En un entorno productivo, los embeddings semánticos serían generados mediante un
proveedor externo (por ejemplo, OpenAI).

Para garantizar reproducibilidad y evitar dependencias externas durante la evaluación,
se ha utilizado una simulación de embeddings que preserva la lógica del sistema de
búsqueda semántica, permitiendo evaluar correctamente la arquitectura y el flujo
del algoritmo.

La relevancia se determina comparando la similitud entre el vector de la consulta
y los vectores de los documentos, seleccionando el documento con mayor similitud.

## Estructura del proyecto
- task1.py: Script principal que contiene la función `semantic_search_engine` y un
  ejemplo de ejecución.
- requirements.txt: Dependencias necesarias para ejecutar la solución.
- README.md: Documentación y explicación de la solución.

## Ejecución
1. Instalar dependencias:
```bash
pip install -r requirements.txt