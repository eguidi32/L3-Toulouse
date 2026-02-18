# Construction d'un circuit eulérien (3) : 
# (recopier les fonctions précédentes après les avoir testées)

# étape 2 : 
# Ecrire une fonction suivant(ChM,G,deg,i), cherchant à partir de la position i, la position (dans le chemin, en partant de 0) du premier sommet du chemin ChM à qui il reste des voisins.
# Cette fonction retourne (True,j) si elle a trouvé le sommet en position j et (False,0) sinon.



# Par exemple:

# Test	Résultat
# G = {1 : [2,4], 2 : [1,3,4,5], 3 : [2,4,5,6], 4 : [1,2,3,5], 5 : [2,3,4,6],6:[3,5]}
# d=degre(G)
# Ch=circuitMax(G,1,d)
# print(d, suivant(Ch,G,d,1))
# {1: 0, 2: 2, 3: 2, 4: 2, 5: 4, 6: 2} (True, 1)

def degre(G):
    deg = {}
    for sommet in G:
        deg[sommet] = len(G[sommet])
    return deg
    
def circuitMax(G,i,deg):
    chemin = [i]
    sommet_courant = i
    while deg[sommet_courant] > 0:
        voisin = G[sommet_courant][0]
        G[sommet_courant].remove(voisin)
        deg[sommet_courant] -= 1
        
        G[voisin].remove(sommet_courant)
        deg[voisin] -= 1
        
        chemin.append(voisin)
        sommet_courant = voisin
        
    return chemin
    
def suivant(ChM, G, deg, i):
    for j in range(i, len(ChM)):
        sommet = ChM[j]
        if deg[sommet] > 0:
            return (True, j)
    return (False, 0)