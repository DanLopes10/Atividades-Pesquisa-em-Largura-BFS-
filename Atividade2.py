from collections import deque

def menor_caminho(grafo, inicio, destino):
    fila = deque([(inicio, 0)])
    visitados = {inicio}
    
    while fila:
        atual, distancia = fila.popleft()
        
        if atual == destino:
            return distancia
        
        for vizinho in grafo.get(atual, []):
            if vizinho not in visitados:
                visitados.add(vizinho)
                fila.append((vizinho, distancia + 1))
    return -1

rotas_sf = {
    "Twin Peaks": ["Castro", "Forest Hill"],
    "Castro": ["Twin Peaks", "Market St"],
    "Market St": ["Castro", "Van Ness"],
    "Van Ness": ["Market St", "Lombard St"],
    "Lombard St": ["Van Ness", "Ponte Golden Gate"],
    "Ponte Golden Gate": ["Lombard St"]
}

print(menor_caminho(rotas_sf, "Twin Peaks", "Ponte Golden Gate"))