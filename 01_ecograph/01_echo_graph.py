# ******************************************************
# Definición de estados
# ******************************************************
'''
Se definen como CLASES.
Suelen heredar de herramientas como TypedDict para definir los tipos de dato.

*TypeDict NO detiene la ejecución del programa si los tipos no se cumplen. Sólo afectan al analizador de tipos que lo esté manejando (VSCode, mypy, pyright...)

'''

from typing import TypedDict # Posibles opciones: TypedDict, classtype y Literal


class EchoState(TypedDict):
    text: str


# ******************************************************
# Definición de nodos
# ******************************************************
'''
Se definen como FUNCIONES que reciben el ESTADO.
Los nodos siempre devuelven un diccionario:

return {"text": upper} -> Tras ejecutar cada nodo, LangGraph actualiza el estado con esos cambios.

Normalmente un nodo se encarga de una funcionalidad concreta.
'''

def node_1(state: EchoState): # No es necesario especificar EchoState. Pero si lo hacemos, Pydantic autorellena con sus valores
    cleaned = state["text"].strip()
    return {"text": cleaned} # Cada 

def node_2(state: EchoState):
    upper = state["text"].upper()
    return {"text": upper}

def node_3(state: EchoState):
    with_signs = f"¡{state['text']}!"
    return {"text": with_signs}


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

# 1. Definición de builder
builder = StateGraph(EchoState)

# 2. Adición de nodos
builder.add_node("cleaner", node_1)
builder.add_node("upper_caser", node_2)
builder.add_node("sign_adder", node_3)

# 3. Conexión de nodos
builder.add_edge(START, "cleaner")
builder.add_edge("cleaner", "upper_caser")
builder.add_edge("upper_caser", "sign_adder")
builder.add_edge("sign_adder", END)

# 4. Compilación del grafo
graph = builder.compile() # Al compilar, el builder genera el grafo

# 5. Visualización del grafo
print(graph.get_graph().draw_ascii())

# 6. Invocación del grafo
response = graph.invoke({"text": "Hola, ¿qué tal?"}) # El grafo devuelve el estado final
print(response)