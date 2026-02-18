# Construction d'un circuit eulérien (fin) : 
# (recopier toutes les fonctions précédentes après les avoir testées)

# étape 4 : Mise en oeuvre de l'algorithme complet.
# Ecrire une fonction euler(G), qui teste si le graphe est eulérien et dans le cas où il l'est, enchaîne les étapes précédentes jusqu'à la construction finale du chemin eulérien.



# Par exemple:

# Test	Résultat
# G = {1 : [2,4], 2 : [1,3,4,5], 3 : [2,4,5,6], 4 : [1,2,3,5], 5 : [2,3,4,6],6:[3,5]}
# print(euler(G))
# [1, 2, 3, 4, 1]
# Avant raccordement
# [1, 2, 3, 4, 1] [2, 4, 5, 2] 1
# Après raccordement
# [1, 2, 4, 5, 2, 3, 4, 1]
# On continue? True 3
# Avant raccordement
# [1, 2, 4, 5, 2, 3, 4, 1] [5, 3, 6, 5] 3
# Après raccordement
# [1, 2, 4, 5, 3, 6, 5, 2, 3, 4, 1]
# On continue? False 0
# [1, 2, 4, 5, 3, 6, 5, 2, 3, 4, 1]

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
    
def raccorder(circuit1,circuit2,pos):
    return circuit1[:pos] + circuit2 + circuit1[pos+1:]
    
def testEuler(G):
    for sommet in G:
        degre = len(G[sommet])
        if degre % 2 != 0:
            print("Le graphe n'est pas eulérien car le sommet ", sommet, " a un degré impair")
            print("Ce graphe n'est pas eulérien")
            return False
    return True
    
def euler(G):
    if not testEuler(G):
        return None
        
    deg = degre(G)
    sommet_depart = list(G.keys())[0]
    circuit = circuitMax(G, sommet_depart, deg)
    print(circuit)
    continuer, pos = suivant(circuit, G, deg, 0)
    while continuer:
        print("Avant raccordement")
        sommet = circuit[pos]
        nouveau_circuit = circuitMax(G, sommet, deg)
        print(circuit, nouveau_circuit, pos)
        print("Après raccordement ")
        
        circuit = raccorder(circuit, nouveau_circuit, pos)
        print(circuit)
        continuer, pos = suivant(circuit, G, deg, 0)
        print("On continue?", continuer, pos)
        
        
    return circuit


   