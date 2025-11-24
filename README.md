# Implementação de busca com grafo do melhor caminho usando A* e NetworkX

Este projeto implementa e demonstra o uso do algoritmo A* para encontrar o caminho de menor custo entre dois pontos em um grafo.  
O objetivo é atender à atividade da disciplina de Inteligência Artificial, modelando um problema como um grafo e solucionando-o de forma clara e reprodutível.

## Objetivo do Projeto

- Modelar um problema de busca usando um grafo ponderado.
- Aplicar o algoritmo A* para encontrar o caminho ótimo.
- Implementar a solução em Python, utilizando a biblioteca NetworkX.
- Demonstrar a execução da solução e explicar cada parte do processo.

## Problema Modelado

O problema escolhido foi:  
“Encontrar o caminho de menor custo entre dois bairros de uma cidade fictícia”.

### Como o problema foi modelado:

- Cada bairro é representado como um nó do grafo.
- Cada rua é representada como uma aresta.
- Cada aresta possui um peso, correspondente à distância entre os bairros.
- O objetivo é ir do bairro “A” ao bairro “F” utilizando o caminho de menor custo total.
- Para auxiliar o algoritmo A*, cada bairro também possui uma posição aproximada (coordenadas x, y), usada para calcular a melhor distância possível através da heurística.

## Algoritmo A*: visão geral

O A* combina:

- g(n) : custo real percorrido até o nó n  
- h(n): estimativa (heurística) do custo restante até o destino  
- f(n) = g(n) + h(n): custo total estimado do caminho passando por n  

A heurística utilizada foi a distância euclidiana entre os pontos no mapa — ela é admissível (não superestima) e garante resultados eficazes.

---

##  Estrutura do Código

O arquivo principal é:

- busca_grafo.py

Ele contém:

1. criação do grafo (bairros, ruas e distâncias);
2. implementação manual do algoritmo A*;
3. uso do A* do próprio NetworkX (para comparação);
4. demonstração impressa dos caminhos e custos.

---

## Como Executar o Projeto

### Pré-requisitos

Você precisa ter instalado:

- Python 3.8+
- Biblioteca NetworkX

Instale o NetworkX com: “pip install networkx”

Execute o código no seu depurador, previamente instalando a biblioteca acima citada.
Caso haja necessidade, editar as cidades de origem e destino no próprio código-fonte
