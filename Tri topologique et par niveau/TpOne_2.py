# G est un graphe simple orienté.

# Ecrire la fonction triNiveaux(G) qui détermine un tri par niveau du graphe G si celui-ci ne contient pas de cycle. Le tri s’arrête lorsqu’on ne trouve plus de sources.
# On détecte donc que G contient un cycle si le tri est terminé alors que les n sommets n’ont pas été triés.
# Le tri par niveau est un dictionnaire dont les clés sont la valeur du niveau et la valeur est l'ensemble des sommets du niveau.
# (Recopier et utiliser la fonction degE)



# Par exemple:

# Test	Résultat
# G= {1: [2,7], 2:[6], 3:[2,4,5], 4:[5], 5:[] , 6:[5,7], 7:[]}
# print( triNiveaux(G))
# Le graphe est sans cycle
# {0: {1, 3}, 1: {2, 4}, 2: {6}, 3: {5, 7}}

def degE(G, i):
    degre_entrant = 0
    for sommet in G:
        if i in G[sommet]:
            degre_entrant += 1
    return degre_entrant
    
def triNiveaux(G):
    n = len(G)
    tri = {}
    niveau = 0
    sommets_tries = set()
    degres = {}
    for sommet in G:
        degres[sommet] = degE(G, sommet)
        
    while len(sommets_tries) < n:
        sources = set()
        for sommet in G:
            if sommet not in sommets_tries and degres[sommet]==0:
                sources.add(sommet)
                
        if len(sources) == 0:
            print("Le graphe est cyclique")
            return tri
            
        tri[niveau] = sources
        sommets_tries.update(sources)
        
        for source in sources:
            for successeur in G[source]:
                degres[successeur] -= 1
                
        niveau += 1
        
    print("Le graphe est sans cycle")
    return tri