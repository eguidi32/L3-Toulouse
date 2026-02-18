# G est un graphe ou un multigraphe non orienté supposé connexe.

# On cherche à déterminer, s'il en existe,  un circuit eulérien dans le graphe G. Ce problème sera encore une fois, résolu pas à pas.

# Commencer par écrire une fonction testEuler(G) testant si un graphe est eulérien (i.e. possède un circuit eulérien). On s'inspirera de la fonction degre(G) calculant les degrés de tous les sommets. On s'arrêtera au plus tôt si le graphe n'est pas eulérien.


# Par exemple:

# Test	Résultat
# G = {1 : [2,4], 2 : [1,3,4,5], 3 : [2,4,5,6], 4 : [1,2,3,5], 5 : [2,3,4,6],6:[3,5]}
# print( testEuler(G))
# True

def testEuler(G):
    for sommet in G:
        degre = len(G[sommet])
        if degre % 2 != 0:
            print("Le graphe n'est pas eulérien car le sommet ", sommet, " a un degré impair")
            return False
    return True