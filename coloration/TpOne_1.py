# G est un graphe simple non orienté.

# On souhaite mettre en oeuvre l'algorithme naïf de coloration des sommets du graphe  G.

# Commencer par écrire la fonction  auxiliaire plusPetitEnDehorsDe(S) 
# qui détermine le plus petit entier >=1 qui n'est pas dans l'ensemble S.
# (Cette fonction sera utile pour déterminer la plus petite couleur non utilisée par un voisin.)



# Par exemple:

# Test	                Résultat
# L={1,4,2,3,6,9,7,8}     print(plusPetitEnDehorsDe(L)) ==> 5

def plusPetitEnDehorsDe(S):
    couleur = 1 
    while couleur in S:
        couleur += 1
    return couleur