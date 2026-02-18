# G est un graphe simple orienté. 

# Avant de mettre en place le tri topologique,  écrire la fonction degE(G,i) calculant le degré entrant du sommet i dans le graphe G.



# Par exemple:

# Test	Résultat
# G= {1: [2,7], 2:[6], 3:[2,4,5], 4:[5], 5:[] , 6:[5,7], 7:[]}
# print( degE(G,5))
# 3

def degE(G, i):
    degre_entrant = 0
    for sommet in G:
        if i in G[sommet]:
            degre_entrant += 1
            
    return degre_entrant