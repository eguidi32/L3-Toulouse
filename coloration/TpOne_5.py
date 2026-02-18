# Ecrire la fonction colorGlouton(G)  qui détermine une coloration du graphe G (représentée par un dictionnaire de couleurs) par l’algorithme glouton.
# On recopiera et on utilisera la fonction noyau de la question précédente.
# Par exemple:

# Test	Résultat
# G = {1 : [2,3,7], 2 : [1,5,6], 3 : [1,5], 4 : [5,6,8], 5 : [2,3,4,7,8],6:[2,4],7:[1,5,8],8:[4,5,7]}
# print( colorGlouton(G))
# {1: 1, 4: 1, 2: 2, 3: 2, 7: 2, 8: 3, 6: 3, 5: 4}

def noyau(S, G):
    S_copie = S.copy()
    N = set()
    for sommet in S_copie:
        adjacent_a_N = False
        for sommet_N in N :
            if sommet_N in G[sommet]:
                adjacent_a_N = True
                break
        if not adjacent_a_N:
            N.add(sommet)
        
    return N

def colorGlouton(G):
    coloration = {}
    sommets_restants = set(G.keys())
    couleur = 1
    while sommets_restants :
        N = noyau(sommets_restants, G)
        for sommet in N:
            coloration[sommet]= couleur
        sommets_restants = sommets_restants - N
        couleur += 1
    return coloration 