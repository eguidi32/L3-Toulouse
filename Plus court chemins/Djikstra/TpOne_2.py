# Recopier la fonction  arcToListe(n,L).

# G est un graphe simple valué et orienté.


# Écrire la fonction Dijkstra1(n,L,s) mettant en œuvre l’algorithme de Dijkstra (version 1) dans le graphe G à partir du sommet s.. 

# G est donné par son nombre de sommets n et la liste de ses arcs. On commencera par le convertir en dictionnaire des listes d'adjacence et matrice de poids M.

# La fonction retournera le couple (Dist,Pere) ou Dist est le dictionnaire donnant la plus courte distance entre le sommet s et le sommet i (infini si i n'est pas accessible) et Pere est le dictionnaire donnant l'arbre collecteur défini par son tableau des pères.




# Par exemple:

# Test	Résultat
# L=[ [1,2,10],[1,3,3],[1,5,6],[2,1,0],[3,2,4],[3,5,2],[4,3,1],[4,5,3],[5,2,0] ,[5,6,1],[6,1,2],[6,2,1]]
# print( Dijkstra1(6,L,1))
# on traite le sommet 1
# on traite le sommet 2
# on traite le sommet 3
# on traite le sommet 5
# on traite le sommet 2
# on traite le sommet 6
# ({1: 0, 2: 5, 3: 3, 4: inf, 5: 5, 6: 6}, {1: 1, 2: 5, 3: 1, 5: 3, 6: 5})

def arcToListe(n, L):
    G = {i: [] for i in range(1, n + 1)}
    M = {}
    for source, destination, poids in L:
        G[source].append(destination)
        M[(source, destination)] = poids
    return (G, M)


def Dijkstra1(n, L, s):
    G, M = arcToListe(n, L)

    Dist = {}
    Pere = {}

    for i in range(1, n + 1):
        Dist[i] = float('inf')

    Dist[s] = 0
    Pere[s] = s

    file = [s]

    while file:
        sommet = file.pop(0)
        print(f"on traite le sommet {sommet}")

        for voisin in G[sommet]:
            nouvelle_dist = Dist[sommet] + M[(sommet, voisin)]
            if nouvelle_dist < Dist[voisin]:
                Dist[voisin] = nouvelle_dist
                Pere[voisin] = sommet
                if voisin not in file:
                    file.append(voisin)

    Pere_final = {}
    for sommet in Pere:
        if Dist[sommet] < float('inf'):
            Pere_final[sommet] = Pere[sommet]

    return (Dist, Pere_final)