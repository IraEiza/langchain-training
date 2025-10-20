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
    type: str
    summary: str


# ******************************************************
# Definición de nodos
# ******************************************************
'''
Se definen como FUNCIONES que reciben el ESTADO.
Los nodos siempre devuelven un diccionario:

return {"text": upper} -> Tras ejecutar cada nodo, LangGraph actualiza el estado con esos cambios.

Normalmente un nodo se encarga de una funcionalidad concreta.
'''

def set_type(state:TextState):
    text = state["text"]
    type = 'empty' if not text else 'shouting' if text.isupper() else 'normal'
    return {"type": type}

def handle_empty(state: TextState):
    return {"summary": f"El texto está vacío."}

def handle_upper(state: TextState):
    return {"summary": f"La palabra {state['text']} está en mayúsculas"}

def handle_lower(state: TextState):
    return {"summary": f"La palabra {state['text']} está en minúsculas"}


# ******************************************************
# Definición de filtros
# ******************************************************
'''
Se definen como FUNCIONES que reciben el ESTADO.
Se añaden en la parte del Edge con add_condicional_edges
'''

def text_filter(state: TextState):
    return state["type"]


# ******************************************************
# Construcción del grafo
# ******************************************************

from langgraph.graph import StateGraph, START, END

builder = StateGraph(TextState)

builder.add_node("set_type", set_type)
builder.add_node("handle_empty", handle_empty)
builder.add_node("handle_upper", handle_upper)
builder.add_node("handle_lower", handle_lower)

builder.add_edge(START, "set_type")
builder.add_conditional_edges("set_type", text_filter, {
    'empty': 'handle_empty',
    'shouting': 'handle_upper',
    'normal': 'handle_lower'
})
builder.add_edge(['handle_empty', 'handle_upper', 'handle_lower'], END) # Se pueden conectar varios nodos a otro usando []

graph = builder.compile()

print(graph.get_graph().draw_ascii())

result = graph.invoke({'text': 'ASKSDGHKSJDFG!!'})
print(result)

result2 = graph.invoke({'text': 'Olakase'})
print(result2)

result3 = graph.invoke({'text': ''})
print(result3)