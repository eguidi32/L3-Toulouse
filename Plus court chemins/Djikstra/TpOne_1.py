# G est un graphe simple valué, orienté.

# Écrire la fonction arcToListe(n,L) en vous inspirant de la fonction areteToListe du TP précédent. Cette fonction prend en paramètre un graphe représenté sous la forme d’une liste d’arêtes, et retourne le graphe G sous forme d’un dictionnaire de listes d’adjacence et la matrice des poids M sous la forme d’un dictionnaire où M[(i,j)] est égal au poids de l’arête (i,j).




# Par exemple:

# Test	Résultat
# L=[ [1,2,10],[1,3,3],[1,5,6],[2,1,0],[3,2,4],[3,5,2],[4,3,1],[4,5,3],[5,2,0] ,[5,6,1],[6,1,2],[6,2,1]]
# print( arcToListe(6,L))
# ({1: [2, 3, 5], 2: [1], 3: [2, 5], 4: [3, 5], 5: [2, 6], 6: [1, 2]}, {(1, 2): 10, (1, 3): 3, (1, 5): 6, (2, 1): 0, (3, 2): 4, (3, 5): 2, (4, 3): 1, (4, 5): 3, (5, 2): 0, (5, 6): 1, (6, 1): 2, (6, 2): 1})

def arcToListe(n, L):
    G = {i: [] for i in range(1, n + 1)}
    M = {}
    
    for source, destination, poids in L:
        G[source].append(destination)
        M[(source, destination)] = poids
    
    return (G, M)