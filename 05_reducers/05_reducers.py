# ******************************************************
# Definición de estados con REDUCER
# ******************************************************
'''
ESTADO:
- Se definen como CLASES.
- Suelen heredar de herramientas como TypedDict para definir los tipos de dato.
- *TypeDict NO detiene la ejecución del programa si los tipos no se cumplen. Sólo afectan al analizador de tipos que lo esté manejando (VSCode, mypy, pyright...)

REDUCER: 
- Se define como FUNCIÓN.
- Personaliza la actualización de un parámetro determinado del estado.
'''

from typing import TypedDict, Annotated

def list_concat_reducer(left, right):
    if not isinstance(left, list):
        left = [left]
    if not isinstance(right, list):
        right = [right]
    return left + right

class Metric(TypedDict):
    metric: str
    value: int

class TextAnalysisState(TypedDict):
    text: str
    metrics: Annotated[list[Metric], list_concat_reducer] # Si es una lista de objetos, podemos definir otro estado para esos objetos (como en Metric)


# ******************************************************
# Definición de nodos
# ******************************************************
'''
Se definen como FUNCIONES que reciben el ESTADO.
Los nodos siempre devuelven un diccionario:

return {"text": upper} -> Tras ejecutar cada nodo, LangGraph actualiza el estado con esos cambios.

Normalmente un nodo se encarga de una funcionalidad concreta.
'''

def count_words(state: TextAnalysisState):
    words = len(state["text"].split())
    return {"metrics": [{"metric": "words", "value": words}]} # Con REDUCER, se devuelve el registro que se quiere incorporar al conjunto entre []

def detect_upper(state: TextAnalysisState):
    upper = sum(1 for c in state["text"] if c.isupper())
    return {"metrics": [{"metric": "uppercase", "value": upper}]}

def detect_punct(state: TextAnalysisState):
    punct = sum(1 for c in state["text"] if c in "!?.,;:")
    return {"metrics": [{"metric": "punctuation", "value": punct}]}


# ******************************************************
# Construcción del grafo
# ******************************************************

from langgraph.graph import StateGraph, START, END

builder = StateGraph(TextAnalysisState)

builder.add_node("count_words", count_words)
builder.add_node("detect_upper", detect_upper)
builder.add_node("detect_punct", detect_punct)

builder.add_edge(START, "count_words")
builder.add_edge(START, "detect_upper")
builder.add_edge(START, "detect_punct")
builder.add_edge(["count_words", "detect_upper", "detect_punct"], END)


graph = builder.compile()

result = graph.invoke({"text": "Hola k ase mai friend?"})
print(result)