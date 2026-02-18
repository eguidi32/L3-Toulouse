# G est un graphe simple non orienté.

# On souhaite maintenant mettre en oeuvre la stratégie gloutonne de coloration des sommets.
# Commencer par écrire la fonction auxiliaire noyau(S,G) qui détermine l'ensemble maximal (au sens de non extensible) de sommets de G inclus dans l'ensemble S et deux à deux non adjacents.
# (On utilisera pour cela la méthode vue en cours et on travaillera sur une copie de S pour ne pas modifier.)




# Par exemple:

# Test	Résultat
# G = {1 : [2,3,7], 2 : [1,5,6], 3 : [1,5], 4 : [5,6,8], 5 : [2,3,4,7,8],6:[2,4],7:[1,5,8],8:[4,5,7]}
# print( noyau({1,2,3,4,5,6},G))
# {1, 4}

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
            