# G est un graphe simple non orienté.

# Modifier la fonction  colorNaive(G) pour écrire la fonction colorWP(G) mettant  en oeuvre  la variante de Welsh et Powell consistant à traiter les sommets dans l'ordre décroissant de leurs degrés. 

# Étant donné un dictionnaire Deg associant chaque sommet (clé) à son degré (valeur), le parcours des clés (i.e. des sommets) dans l’ordre décroissant des degrés s’effectue à l’aide

# de l’idiome suivant : 

# for sommet in sorted(Deg, key=Deg.get, reverse=True) :



# Par exemple:

# Test	Résultat
# G = {1 : [2,7], 2 : [1,5,6], 3 : [1,5], 4 : [5,6,8], 5 : [2,3,4,7,8],6:[2,4],7:[1,5,8],8:[4,5,7]}
# print( colorWP(G))
# {5: 1, 2: 2, 4: 2, 7: 2, 8: 3, 1: 1, 3: 2, 6: 1}

def colorWP(G):
    Deg = {}
    for sommet in G:
        Deg[sommet]= len(G[sommet])
        
    coloration = {}
    for sommet in sorted(Deg, key=Deg.get, reverse=True):
        couleursVoisins = set()
        for voisin in G[sommet]:
            if voisin in coloration:
                couleursVoisins.add(coloration[voisin])
                
        couleur = 1
        while couleur in couleursVoisins:
            couleur += 1
    
        coloration[sommet]=couleur
    return coloration
    