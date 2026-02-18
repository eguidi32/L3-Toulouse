# Ecrire la fonction colorBack(G,k)  testant l'existence d'une coloration des sommets de G à l'aide de k couleurs par exploration complète avec k couleurs. Si une telle coloration n'est pas trouvée, on retournera le dictionnaire vide.

# Comme toujours avec l'exploration complète, on utilisera une fonction récursive essaie(i, G, color, k) tentant de trouver une coloration de G à partir du sommet i.
# Par exemple:

# Test	Résultat
# G = {1 : [2,3,7], 2 : [1,5,6], 3 : [1,5], 4 : [5,6,8], 5 : [2,3,4,7,8],6:[2,4],7:[1,5,8],8:[4,5,7]}
# print( colorBack(G,3))
# {1: 1, 2: 2, 3: 2, 4: 2, 5: 1, 6: 1, 7: 2, 8: 3}

def colorBack(G, k):
    sommets = list(G.keys())
    color = {}
    
    def essaie(i, G, color, k):
        if i == len(sommets):
            return True
        
        sommet = sommets[i]
        
        for couleur in range(1, k + 1):
            valide = True
            for voisin in G[sommet]:
                if voisin in color and color[voisin] == couleur:
                    valide = False
                    break
            
            if valide:
                color[sommet] = couleur
                if essaie(i + 1, G, color, k):
                    return True
                del color[sommet]
        
        return False
    
    if essaie(0, G, color, k):
        return color
    else:
        return {}
