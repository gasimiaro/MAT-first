from collections import deque

# Déplacements possibles d'un cavalier sur un échiquier
deplacements = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]

# Fonction pour vérifier si une case est valide sur l'échiquier
def est_valide(x, y, n):
    return 0 <= x < n and 0 <= y < n

# Fonction BFS pour trouver le chemin le plus court
def bfs_parcours(start, end, n):
    # Queue pour BFS (éléments sous forme (x, y, chemin))
    queue = deque([(start[0], start[1], [start])])
    visited = set()
    visited.add(start)
    
    while queue:
        x, y, chemin = queue.popleft()
        
        # Si la destination est atteinte, retourner le chemin
        if (x, y) == end:
            return chemin
        
        # Exploration des voisins du cavalier
        for dx, dy in deplacements:
            nx, ny = x + dx, y + dy
            if est_valide(nx, ny, n) and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append((nx, ny, chemin + [(nx, ny)]))
    
    return None  # Aucun chemin trouvé

# Test avec un échiquier 8x8
n = 8  # Taille de l'échiquier (8x8)
start = (0, 0)  # Position de départ (en haut à gauche)
end = (7, 7)    # Position d'arrivée (en bas à droite)

# Trouver le chemin
chemin = bfs_parcours(start, end, n)

# Affichage du chemin
if chemin:
    print("Le chemin le plus court du cavalier est :")
    for coord in chemin:
        print(coord)
else:
    print("Aucun chemin trouvé.")







# Exemple de code ASCII
caractere = 'A'
code_ascii = ord(caractere)
print(f"Le code ASCII de '{caractere}' est {code_ascii}")



# Exemple inverse : obtenir un caractère à partir du code ASCII
code_ascii = 65
caractere = chr(code_ascii)
print(f"Le caractère correspondant au code ASCII {code_ascii} est '{caractere}'")



# Convertir une chaîne en codes ASCII
chaine = "Hello"
codes_ascii = [ord(c) for c in chaine]
print(f"Les codes ASCII de '{chaine}' sont {codes_ascii}")


# Convertir une liste de codes ASCII en une chaîne de caractères
codes_ascii = [72, 101, 108, 108, 111]
chaine = ''.join([chr(code) for code in codes_ascii])
print(f"Les caractères correspondants aux codes ASCII {codes_ascii} sont '{chaine}'")


def decalage_chaine(chaine, decalage):
    result = ""
    for char in chaine:
        # On applique un décalage sur le code ASCII du caractère
        result += chr((ord(char) + decalage) % 256)  # %256 pour éviter de sortir des bornes de l'ASCII étendu
    return result

# Exemple d'utilisation
texte = "Hello"
decalage = 3
texte_decale = decalage_chaine(texte, decalage)
print(f"Le texte '{texte}' avec un décalage de {decalage} devient '{texte_decale}'")


# Convertir une chaîne en binaire
def chaine_to_binaire(chaine):
    return ' '.join(format(ord(c), '08b') for c in chaine)

# Exemple d'utilisation
chaine = "Hello"
binaire = chaine_to_binaire(chaine)
print(f"Les codes binaires de '{chaine}' sont : {binaire}")



def afficher_codes_ascii(chaine):
    for char in chaine:
        ascii_code = ord(char)
        print(f"'{char}' -> Décimal: {ascii_code}, Hex: {hex(ascii_code)}, Binaire: {bin(ascii_code)}")

# Exemple d'utilisation
chaine = "ABC"
afficher_codes_ascii(chaine)




# lambda arguments: expression


# Liste d'exemples
nombres = [1, 2, 3, 4, 5]

# Utilisation de map avec lambda
resultat = list(map(lambda x: x + 2, nombres))
print(resultat)  # Sortie : [3, 4, 5, 6, 7]






# Liste d'exemples
nombres = [1, 2, 3, 4, 5, 6, 7, 8]

# Utilisation de filter avec lambda pour garder uniquement les nombres pairs
pairs = list(filter(lambda x: x % 2 == 0, nombres))
print(pairs)  # Sortie : [2, 4, 6, 8]




from functools import reduce

# Liste d'exemples
nombres = [1, 2, 3, 4, 5]

# Utilisation de reduce avec lambda pour calculer la somme
somme = reduce(lambda x, y: x + y, nombres)
print(somme)  # Sortie : 15




# Liste d'exemples
personnes = [("Alice", 25), ("Bob", 30), ("Charlie", 20)]

# Utilisation de lambda pour trier par l'âge (deuxième élément de chaque tuple)
personnes_triees = sorted(personnes, key=lambda x: x[1])
print(personnes_triees)  # Sortie : [('Charlie', 20), ('Alice', 25), ('Bob', 30)]




# Fonction lambda pour une expression quadratique
f = lambda x: x**2 + 2*x + 1

# Appliquer la fonction à un nombre
resultat = f(3)
print(resultat)  # Sortie : 16


# Dictionnaire d'exemple
d = {'a': 1, 'b': 2, 'c': 3}

# Appliquer un lambda pour incrémenter chaque valeur
d = {k: (lambda v: v + 1)(v) for k, v in d.items()}
print(d)  # Sortie : {'a': 2, 'b': 3, 'c': 4}




# Liste de personnes
personnes = [("Alice", 30), ("Bob", 25), ("Charlie", 25), ("David", 35)]

# Trier d'abord par âge puis par nom
personnes_triees = sorted(personnes, key=lambda x: (x[1], x[0]))
print(personnes_triees)  # Sortie : [('Bob', 25), ('Charlie', 25), ('Alice', 30), ('David', 35)]



# Fonction lambda pour vérifier la parité d'un nombre
parite = lambda x: "Pair" if x % 2 == 0 else "Impair"

# Tester la fonction lambda
print(parite(4))  # Sortie : Pair
print(parite(7))  # Sortie : Impair
