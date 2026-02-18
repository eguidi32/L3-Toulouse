# G est un graphe simple orienté.

# Ecrire la fonction triTopo(G) qui détermine un tri topologique du graphe G si celui-ci ne contient pas de  cycle. Le tri s’arrête lorsqu’on ne trouve plus de sources.
# On détecte donc que G contient un cycle si le tri est terminé alors que les n sommets n’ont pas été triés.
# Le tri topologique est représenté par une liste.
# (Recopier et utiliser la fonction degE)


# Par exemple:

# Test	Résultat
# G= {1: [2,7], 2:[6], 3:[2,4,5], 4:[5], 5:[] , 6:[5,7], 7:[]}
# print( triTopo(G))
# Le graphe est sans cycle
# [1, 3, 2, 4, 6,

def degE(G, i):
    degre_entrant = 0
    for sommet in G:
        if i in G[sommet]:
            degre_entrant += 1
    return degre_entrant


def triTopo(G):
    n = len(G)
    tri = []
    degres = {}
    for sommet in G:
        degres[sommet] = degE(G, sommet)
    traites = set()
    while len(traites) < n:
        source = None
        for sommet in sorted(G.keys()):
            if sommet not in traites and degres[sommet] == 0:
                source = sommet
                break
        if source is None:
            print("Le graphe est cyclique")
            return tri
        tri.append(source)
        traites.add(source)
        for successeur in G[source]:
            degres[successeur] -= 1
    print("Le graphe est sans cycle")
    return tri