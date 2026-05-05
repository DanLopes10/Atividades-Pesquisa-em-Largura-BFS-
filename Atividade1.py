from collections import deque

grafo = {}
grafo["Voce"] = ["Alice", "Bob", "Claire"]
grafo["Bob"] = ["Anuj", "Peggy"]
grafo["Alice"] = ["Peggy"]
grafo["Claire"] = ["Thom", "Jonny"]
grafo["Anuj"] = []
grafo["Peggy"] = []
grafo["Thom"] = []
grafo["Jonny"] = []


def pessoa_e_vendedor(nome):
    return nome[-1].lower() == 'm'

def buscar_vendedor(nome_inicial):
    fila_de_busca = deque(grafo[nome_inicial])
    verificados = set()

    while fila_de_busca:
        pessoa = fila_de_busca.popleft() 
        
        if pessoa not in verificados:
            if pessoa_e_vendedor(pessoa):
                print(f"Encontramos um vendedor de mangas! É {pessoa}.")
                return True
            else:
                fila_de_busca.extend(grafo[pessoa])
                verificados.add(pessoa)
                
    print("Infelizmente nenhum vendedor foi encontrado na sua rede.")
    return False

buscar_vendedor("Voce")