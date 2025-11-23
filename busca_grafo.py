"""
Problema a ser resolvido: encontrar a melhor rota entre os bairros de uma cidade fictícia usando um algoritmo de busca, para assim encontrar a melhor distância dadas as localizações em que se encontram. Utilizaremos a biblioteca networkx para auxiliar a comparação dos caminhos a serem percorridos dentro do grafo.

- Nós ou vértices: bairros
- Arestas: caminhos entre os bairros
- Peso: distância entre os caminhos
- Heurística: considerando todos os caminhos disponíveis, o algoritmo irá comparar as distâncias a serem percorridas de acordo com a distância que ainda falta para chegar ao seu objetivo. Dessa forma, economizando recursos.
"""

import heapq
import math
import networkx as nx


def criar_grafo_cidade():
    """
    Cria um grafo ponderado representando uma cidade fictícia, para ilustração da solução da busca.
    Cada nó possui uma posição (x, y) usada para o cálculo da melhor distância a ser percorrida, de acordo com seu peso.
    """
    G = nx.Graph()

    # Posições fictícias dos bairros (para a heurística)
    posicoes = {
        "A": (0, 0),
        "B": (2, 1),
        "C": (4, 0),
        "D": (1, 3),
        "E": (3, 4),
        "F": (5, 3),
    }

    # Adicionando os nós com atributo 'pos'
    for bairro, coord in posicoes.items():
        G.add_node(bairro, pos=coord)

    # Arestas com peso = distância (em km)
    # representação: (u, v, peso)
    ruas = [
        ("A", "B", 2.2),
        ("A", "D", 3.0),
        ("B", "C", 2.2),
        ("B", "D", 2.0),
        ("B", "E", 3.0),
        ("C", "F", 3.0),
        ("D", "E", 2.0),
        ("E", "F", 2.2),
    ]

    for u, v, dist in ruas:
        G.add_edge(u, v, weight=dist)

    return G


def heuristica_euclidiana(G, no_atual, no_objetivo):
    """
    Heurística h(n): distância em linha reta (euclidiana) entre 'no_atual' e 'no_objetivo'.

    É admissível, pois nunca superestima o verdadeiro custo em um grafo. Pois o
    peso das arestas representada no relacionamento é baseado em distâncias físicas, reais. Não apenas em linha reta.
    """
    x1, y1 = G.nodes[no_atual]["pos"]
    x2, y2 = G.nodes[no_objetivo]["pos"]
    return math.dist((x1, y1), (x2, y2))


def astar_personalizado(G, inicio, objetivo):
    """
    Implementação manual do A* usando um grafo do NetworkX.

    Irá retornar:
        caminho (lista de nós) e custo total (float).
    """
    # Fila de prioridade: elementos são (f(n), contador, nó)
    # 'contador' serve só para desempate no heapq (para que possamos extrair e comparar e reinserir os itens dentro dos elementos) 
    fila = []
    contador = 0

    # g[n]: custo do caminho do início até a chegada no bairro pretendido “n”
    g = {inicio: 0.0}

    # pai[n]: quem vem antes de “n” no melhor caminho encontrado até então
    pai = {inicio: None}

    # f(n) = g(n) + h(n)
    f_inicio = heuristica_euclidiana(G, inicio, objetivo)
    heapq.heappush(fila, (f_inicio, contador, inicio))

    visitados = set()

    while fila:
        _, _, atual = heapq.heappop(fila)

        # Se chegamos ao objetivo, reconstruímos o caminho
        if atual == objetivo:
            caminho = []
            no = objetivo
            while no is not None:
                caminho.append(no)
                no = pai[no]
            caminho.reverse()
            return caminho, g[objetivo]

        if atual in visitados:
            continue
        visitados.add(atual)

        # Explorando os vizinhos
        for vizinho in G.neighbors(atual):
            peso_aresta = G[atual][vizinho]["weight"]
            novo_g = g[atual] + peso_aresta

            # Se ainda não tínhamos g[vizinho] ou encontramos caminho melhor
            if vizinho not in g or novo_g < g[vizinho]:
                g[vizinho] = novo_g
                pai[vizinho] = atual
                contador += 1
                f_vizinho = novo_g + heuristica_euclidiana(G, vizinho, objetivo)
                heapq.heappush(fila, (f_vizinho, contador, vizinho))

    # Se a fila esvaziar, não há caminho
    return None, math.inf


def astar_networkx(G, inicio, objetivo):
    """
    Utilização da função pronta do NetworkX para A*.
    Útil para comparar com a nossa implementação manual.
    """
    def h(n1, n2):
        return heuristica_euclidiana(G, n1, n2)

    caminho = nx.astar_path(G, inicio, objetivo, heuristic=h, weight="weight")
    custo = nx.astar_path_length(G, inicio, objetivo, heuristic=h, weight="weight")
    return caminho, custo


def main():
    print("=== Busca de melhor rota em cidade fictícia usando A* ===")

    G = criar_grafo_cidade()

    # Aqui definimos a origem e destino dos bairros que desejamos encontrar a melhor rota
    inicio = "A"
    objetivo = "F"

    print(f"Nó inicial: {inicio}")
    print(f"Nó objetivo: {objetivo}\n")

    print("-> Executando A* (implementação própria)") #utilizando as posições das coordenadas dos pontos que inserimos no começo do código
    caminho1, custo1 = astar_personalizado(G, inicio, objetivo)
    print(f"Caminho encontrado: {caminho1}")
    print(f"Custo total: {custo1:.2f}\n")

    print("-> Executando A* usando NetworkX (para comparação)")
    caminho2, custo2 = astar_networkx(G, inicio, objetivo)
    print(f"Caminho encontrado: {caminho2}")
    print(f"Custo total: {custo2:.2f}\n")

    print("Observação: os caminhos e custos devem ser iguais (ou muito próximos).")


if __name__ == "__main__":
    main()
