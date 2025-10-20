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
    input: str
    chars: int
    words: int
    upper: str
    report: dict


# ******************************************************
# Definición de nodos
# ******************************************************
'''
Se definen como FUNCIONES que reciben el ESTADO.
Los nodos siempre devuelven un diccionario:

return {"text": upper} -> Tras ejecutar cada nodo, LangGraph actualiza el estado con esos cambios.

Normalmente un nodo se encarga de una funcionalidad concreta.
'''

def count_chars(state: TextState):
    char_num = len(state['input'])
    return {"char_num": char_num}

def count_words(state: TextState):
    words = len([w for w in state["input"].split() if w])
    return {"words": words}

def to_upper(state: TextState):
    return {"upper": state["input"].upper()}

def merge(state: TextState):
    chars = state.get("chars", 0) # Usa .get() cuando no tengas la certeza de que te vaya a llegar algo para poner un valor por defecto
    words = state.get("words", 0)
    upper = state.get("upper", "")
    return {
        "chars": chars,
        "words": words,
        "upper": upper,
        "report": f"La frase \"{upper}\" tiene {chars} caracteres y {words} palabras."
    }


# ******************************************************
# Construcción del grafo
# ******************************************************

from langgraph.graph import StateGraph, START, END

builder = StateGraph(TextState)

builder.add_node("count_chars", count_chars)
builder.add_node("count_words", count_words)
builder.add_node("to_upper", to_upper)
builder.add_node("merge", merge)

builder.add_edge(START, "count_chars")
builder.add_edge(START, "count_words")
builder.add_edge(START, "to_upper")
builder.add_edge(["count_chars", "count_words", "to_upper"], "merge")

graph = builder.compile()

result = graph.invoke({"input": "Hola muy buenas, kase"})
print(result)