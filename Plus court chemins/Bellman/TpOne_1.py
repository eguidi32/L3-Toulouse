# Modifier la fonction arcToListe en arcToListes(n,L) pour retourner les dictionnaires P des prédécesseurs, G des successeurs, et la matrice (dictionnaire) des poids P.


# Par exemple:

# Test	Résultat
# L=[ [1,2,10],[1,3,3],[1,5,6],[2,1,0],[3,2,4],[3,5,2],[4,3,1],[4,5,3],[5,2,0] ,[5,6,1],[6,1,2],[6,2,1]]
# print( arcToListes(6,L))
# ({1: [2, 6], 2: [1, 3, 5, 6], 3: [1, 4], 4: [], 5: [1, 3, 4], 6: [5]}, {1: [2, 3, 5], 2: [1], 3: [2, 5], 4: [3, 5], 5: [2, 6], 6: [1, 2]}, {(1, 2): 10, (1, 3): 3, (1, 5): 6, (2, 1): 0, (3, 2): 4, (3, 5): 2, (4, 3): 1, (4, 5): 3, (5, 2): 0, (5, 6): 1, (6, 1): 2, (6, 2): 1})

def arcToListes(n, L):
    P = {i: [] for i in range(1, n+1)}
    G = {i: [] for i in range(1, n+1)}
    W = {}
    for arc in L:
        source, destination, poids = arc
        G[source].append(destination)
        P[destination].append(source)
        W[(source, destination)] = poids
        
    return (P, G, W)
        