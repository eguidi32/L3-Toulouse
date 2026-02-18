# Écrire la fonction Bellman(n,L,,s) mettant en œuvre l’algorithme de Bellman à partir du sommet s.
# (Recopier et utiliser la fonction précédente arcoListes(n,L)



# Par exemple:

# Test	Résultat
# L=[ [1,2,1],[1,3,-2],[2,4,-2],[3,2,1],
#      [3,4,5],[3,5,4],[5,6,-1],[6,4,-5]]
# print( Bellman(6,L,1))
# {1: 0, 2: inf, 3: inf, 4: inf, 5: inf, 6: inf} {1: 1}
# F= [3] degE= {1: 0, 2: 1, 3: 0, 4: 3, 5: 1, 6: 1}
# F= [2, 5] dist= {1: 0, 2: inf, 3: -2, 4: inf, 5: inf, 6: inf}
# F= [5] dist= {1: 0, 2: -1, 3: -2, 4: inf, 5: inf, 6: inf}
# F= [6] dist= {1: 0, 2: -1, 3: -2, 4: inf, 5: 2, 6: inf}
# F= [4] dist= {1: 0, 2: -1, 3: -2, 4: inf, 5: 2, 6: 1}
# F= [] dist= {1: 0, 2: -1, 3: -2, 4: -4, 5: 2, 6: 1}
# ({1: 0, 2: -1, 3: -2, 4: -4, 5: 2, 6: 1}, {1: 1, 3: 1, 2: 3, 5: 3, 6: 5, 4: 6})

def arcToListes(n, L):
    P = {i: [] for i in range(1, n + 1)}
    G = {i: [] for i in range(1, n + 1)}
    W = {}
    
    for arc in L:
        source, destination, poids = arc
        G[source].append(destination)
        P[destination].append(source)
        W[(source, destination)] = poids
    
    return (P, G, W)


def Bellman(n, L, s):
    P, G, W = arcToListes(n, L)
    
    dist = {i: float('inf') for i in range(1, n + 1)}
    dist[s] = 0
    
    pere = {s: s}
    
    degE = {i: len(P[i]) for i in range(1, n + 1)}
    
    print(dist, pere)
    
    for successeur in G[s]:
        degE[successeur] -= 1
    
    F = [i for i in range(1, n + 1) if degE[i] == 0 and i != s]
    
    print(f"F= {F} degE= {degE}")
    
    while F:
        u = F.pop(0)
        
        min_dist = float('inf')
        meilleur_pred = None
        
        for pred in P[u]:
            nouvelle_dist = dist[pred] + W[(pred, u)]
            if nouvelle_dist < min_dist:
                min_dist = nouvelle_dist
                meilleur_pred = pred
        
        if meilleur_pred is not None:
            dist[u] = min_dist
            pere[u] = meilleur_pred
        
        for successeur in G[u]:
            degE[successeur] -= 1
            if degE[successeur] == 0 and successeur not in F:
                F.append(successeur)
        
        print(f"F= {F} dist= {dist}")
    
    return (dist, pere)