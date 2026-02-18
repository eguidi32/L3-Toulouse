# Construction d'un circuit eulérien  : 

# étape 3 : 
# Ecrire une fonction auxiliaire raccorder(circuit1,circuit2,pos) effectuant le raccordement de deux circuits à la position i (le premier et le dernier élément du circuit2 étant donc égaux à circuit1[pos])





# Par exemple:

# Test	Résultat
# print(raccorder([1,2,3,4,5,6,1],[3,7,8,9,3],2))   
# [1, 2, 3, 7, 8, 9, 3, 4, 5, 6, 1]

def raccorder(circuit1,circuit2,pos):
    return circuit1[:pos] + circuit2 + circuit1[pos+1:]
    