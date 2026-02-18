# G est un graphe simple non orienté.

# Ecrire la fonction  colorNaive(G) mettant  en oeuvre l'algorithme naïf de coloration des sommets d'un graphe. La coloration sera représentée par un dictionnaire des couleurs 



# Par exemple:

# Test	Résultat
# G = {1 : [2,7], 2 : [1,5,6], 3 : [1,5], 4 : [5,6,8], 5 : [2,3,4,7,8],6:[2,4],7:[1,5,8],8:[4,5,7]}
# print( colorNaive(G))
# {1: 1, 2: 2, 3: 2, 4: 1, 5: 3, 6: 3, 7: 2, 8: 4}

def colorNaive(G):
    coloration = {}
    for sommet in G:
        couleursVoisins = set()
        for voisin in G[sommet]:
            if voisin in coloration: 
                couleursVoisins.add(coloration[voisin])
                
        couleur = 1
        while couleur in couleursVoisins:
            couleur += 1
        coloration[sommet] = couleur 
    return coloration 