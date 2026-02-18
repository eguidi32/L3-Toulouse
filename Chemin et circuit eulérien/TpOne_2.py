# Construction d'un circuit eulérien (2) : 
# On va reprendre point par point la méthode de construction d'un circuit eulérien étudiée en cours : 

# étape 1 : 
# Ecrire la fonction degre(G) calculant le dictionnaire des degrés des sommets de G. 
# Puis écrire une fonction circuitMax(G,i,deg) construisant un chemin simple maximal (non extensible) issu du sommet i


# Par exemple:

# Test	Résultat
# G = {1 : [2,4], 2 : [1,3,4,5], 3 : [2,4,5,6], 4 : [1,2,3,5], 5 : [2,3,4,6],6:[3,5]}
# print( circuitMax(G,1,degre(G)))
# [1, 2, 3, 4, 1]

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