# ******************************************************
# Definición de estados
# ******************************************************
'''
Se definen como CLASES.
Suelen heredar de herramientas como TypedDict para definir los tipos de dato.

*TypeDict NO detiene la ejecución del programa si los tipos no se cumplen. Sólo afectan al analizador de tipos que lo esté manejando (VSCode, mypy, pyright...)
'''

from typing import TypedDict

class TextState(TypedDict):
    text: str
    num_words: int



# ******************************************************
# Definición de nodos
# ******************************************************
'''
Se definen como FUNCIONES que reciben el ESTADO.
Los nodos siempre devuelven un diccionario:

return {"text": upper} -> Tras ejecutar cada nodo, LangGraph actualiza el estado con esos cambios.

Normalmente un nodo se encarga de una funcionalidad concreta.
'''
import re

_whitespace_re = re.compile(r"\s+")
_word_re = re.compile(r"\b\w+\b", flags=re.UNICODE)

def clean (state: TextState):
    raw = state['text']
    cleaned = ''.join(char for char in raw if char.isprintable or char.isspace)
    cleaned = _whitespace_re.sub(" ", cleaned)
    print(cleaned)
    return {"text": cleaned}

def lower (state:TextState):
    raw = state['text']
    norm = raw.lower()
    print(norm)
    return {"text": norm}

def count(state: TextState):
    clean = state["text"]
    num_words = len(_word_re.findall(clean))
    return {"num_words": num_words}

def report(state: TextState):
    return {"clean": state["text"], "num_words": state["num_words"]}


# ******************************************************
# Construcción del grafo
# ******************************************************

'''
1. Se define el builder
2. Se añaden los nodos (de forma inconexa, como piezas tiradas en una caja de lego)
3. Se añaden los edge (conexión de nodos)
4. Se compila
5. Opcional: se visualiza
6. Se invoca (ejecuta)
'''

from langgraph.graph import StateGraph, START, END

builder = StateGraph(TextState)

builder.add_node("clean", clean)
builder.add_node("lower", lower)
builder.add_node("count", count)
builder.add_node("report", report)

builder.add_edge(START, "clean")
builder.add_edge("clean", "lower")
builder.add_edge("lower", "count")
builder.add_edge("count", "report")
builder.add_edge("report", END)

graph = builder.compile()

print(graph.get_graph().draw_ascii())

result = graph.invoke({"text": "HolA,   k aSe   ? "})
print(result)