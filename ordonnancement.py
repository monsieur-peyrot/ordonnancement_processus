import statistics, math

def creation_processus():
    """
    Fonction ne prenant pas d'arguments. Elle renvoie deux listes : la première
    contient les temps d'arrivage des différents processus, la seconde contient
    les temps d'exécution des différents processus.
    """
    temps_arrivage = []
    temps_execution = []
    print(" ")
    nombre_processus = int(input("Entrez le nombre de processus à ordonnancer ?"))
    for i in range(nombre_processus):
        print(" ")
        print("Processus n°", i + 1)
        arrivage = int(input("Temps d'arrivage ?"))
        print("Temps d'arrivage = ", arrivage)
        temps_arrivage.append(arrivage)
        execution = int(input("Temps d'exécution ?"))
        print("Temps d'exécution = ", execution)
        temps_execution.append(execution)
    return temps_arrivage, temps_execution

def fifo(temps_arrivage, temps_execution):
    """
    Ordonnancement FIFO (First In, First Out)
    En arguments : liste des temps d'arrivage, liste des temps d'exécution
    Renvoie une liste contenant les processus ordonnancés
    """
    processus_ordonnances = []
    arrivage = temps_arrivage.copy()
    execution = temps_execution.copy()
    numero_processus = []
    for i in range(len(temps_arrivage)):
        numero_processus.append(i+1)
    for i in range(len(temps_arrivage), 0, -1):
        index_temps_mini = 0
        for j in range(1,i):
            if arrivage[j] < arrivage[index_temps_mini]:
                index_temps_mini = j
        processus_ordonnances = processus_ordonnances + [numero_processus.pop(index_temps_mini)] * execution.pop(index_temps_mini)
        poubelle = arrivage.pop(index_temps_mini)
    return processus_ordonnances

def tourniquet(temps_arrivage, temps_execution, quantum):
    """
    Ordonnancement selon l'algorithme du tourniquet (Round Robin)
    En arguments : liste des temps d'arrivage, liste des temps d'exécution, quantum
    Renvoie une liste contenant les processus ordonnancés
    """
    processus_ordonnances = []
    nombre_processus = len(temps_arrivage)
    nombre_processus_termines = 0
    temps = 0
    numero_processus_elu = 0
    index = [0] * nombre_processus
    processus_termines = [False] * nombre_processus
    fini = False
    while not(fini):
        if temps >= temps_arrivage[numero_processus_elu] and processus_termines[numero_processus_elu] == False:
            for i in range(quantum):
                if index[numero_processus_elu] < temps_execution[numero_processus_elu]:
                    processus_ordonnances.append(numero_processus_elu + 1)
                    index[numero_processus_elu] += 1
                    temps += 1
            if index[numero_processus_elu] >= temps_execution[numero_processus_elu]:
                nombre_processus_termines += 1
                processus_termines[numero_processus_elu] = True
                if nombre_processus_termines == nombre_processus:
                    fini = True
        numero_processus_elu += 1
        if numero_processus_elu == nombre_processus:
            numero_processus_elu = 0
    return processus_ordonnances

def calculs_sejour_attente(processus_ordonnances, temps_arrivage, temps_execution):
    """ Calcule les temps de séjour et d'attente des processus selon leur méthode
        d'ordonnancement.
    En arguments : liste contenant les processus ordonnancés (comme renvoyée par "fifo"
                   ou "tourniquet", liste des temps d'arrivage des différents processus,
                   liste des temps d'exécution des processus.
    Renvoie deux listes : les temps de séjour et les temps d'attente des différents processus
    """
    nombre_processus = len(temps_arrivage)
    longueur_file = len(processus_ordonnances)
    temps_sortie = [0] * nombre_processus
    temps_sejour = [0] * nombre_processus
    temps_attente = [0] * nombre_processus
    for i in range(nombre_processus):
        temps_sortie[i] = 0
        for j in range(longueur_file):
            if processus_ordonnances[j] == i + 1:
                temps_sortie[i] = j
        temps_sortie[i] += 1
        temps_sejour[i] = temps_sortie[i] - temps_arrivage[i]
        temps_attente[i] = temps_sejour[i] - temps_execution[i]
    return temps_sejour, temps_attente

def affichage_processus_ordonnances(processus_ordonnances):
    """
    Renvoie les processus ordonnancés sous forme d'une chaîne de caractères
    pour affichage.
    En argument : liste des processus ordonnancés
    Renvoie une chaîne de caractère correspondant aux processus ordonnancés
    """
    resultat = ""
    for i in range(len(processus_ordonnances)):
        resultat = resultat + chr(64 + processus_ordonnances[i])
    return resultat

# Jeu de test, correspondant à l'exemple de l'exercice du cours

#temps_arrivage = [0, 1, 2, 3, 4]
#temps_execution = [4, 3, 2, 3, 5]

#temps_arrivage = [0, 2, 3, 10, 12, 15]
#temps_execution = [9, 8, 3, 4, 1, 4]

#temps_arrivage = [0, 3, 5, 6]
#temps_execution = [8, 6, 2, 1]

temps_arrivage = [0, 2, 4]
temps_execution = [7, 3, 6]

# Affichage de la chronologie d'arrivée des processus :

print()
print()
print("    ******************************************")
print("    ****** ORDONNANCEMENT DES PROCESSUS ******")
print("    ******************************************")
print()
print("          11111111112222222222333333333344444444445")
print("012345678901234567890123456789012345678901234567890")
print("|         |         |         |         |         |")
for i in range(len(temps_arrivage)):
    print(" " * temps_arrivage[i] + chr(65 + i) * temps_execution[i])

# Affichage des temps d'arrivage, des temps d'exécution, et du temps d'exécution moyen

print()
print("Temps d'arrivage des différents processus :", temps_arrivage)
print("Temps d'exécution des différents processus :", temps_execution)
print()
print("Temps d'exécution moyen par processus :", math.ceil(sum(temps_execution)/len(temps_execution)*10)/10)

# Création de trois listes pour stocker les temps d'attente et de séjour moyens,
# ainsi que la moyenne des deux

temps_sejour = []
temps_attente = []
moyennes = []

# Ordonnancement selon la méthode FIFO, avec affichage des processus ordonnancés, temps
# de séjour des processus, temps d'attente des procesus, et temps d'attente moyen

print()
print("Ordonnancement avec la méthode FIFO :")
ordonnancement_fifo = fifo(temps_arrivage, temps_execution)
print("Processus ordonnancés selon :",  affichage_processus_ordonnances(ordonnancement_fifo))
calcul_fifo = calculs_sejour_attente(ordonnancement_fifo, temps_arrivage, temps_execution)
print("Temps de séjour :", calcul_fifo[0])
print("Temps d'attente :", calcul_fifo[1])
temps_sejour_moyen_fifo = math.ceil(statistics.mean(calcul_fifo[0])*10)/10
temps_attente_moyen_fifo = math.ceil(statistics.mean(calcul_fifo[1])*10)/10
temps_sejour.append(temps_sejour_moyen_fifo)
temps_attente.append(temps_attente_moyen_fifo)
moyenne = (temps_sejour_moyen_fifo + temps_attente_moyen_fifo) / 2
moyennes.append(math.ceil(moyenne*10)/10)
print("Soit un temps d'attente moyen de :", temps_attente_moyen_fifo)
print("Et un temps de séjour moyen de   :", temps_sejour_moyen_fifo)

# On teste l'ordonnancement selon la méthode du tourniquet en faisant varier le quantum
# entre 1 et le temps d'exécution maximal. Pour chaque valeur du quantum, affichage des
# processus ordonnancés, temps de séjour des processus, temps d'attente des procesus, et
# temps d'attente moyen par processus

for quantum in range(1, max(temps_execution) + 1):
    print()
    print("Ordonnancement avec la méthode du tourniquet : (quantum =", quantum, ")")
    ordonnancement_tourniquet = tourniquet(temps_arrivage, temps_execution, quantum)
    print("Processus ordonnancés selon :", affichage_processus_ordonnances(ordonnancement_tourniquet))
    calcul_tourniquet = calculs_sejour_attente(ordonnancement_tourniquet, temps_arrivage, temps_execution)
    print("Temps de séjour :", calcul_tourniquet[0])
    print("Temps d'attente :", calcul_tourniquet[1])
    temps_sejour_moyen_tourniquet = math.ceil(statistics.mean(calcul_tourniquet[0])*10)/10
    temps_attente_moyen_tourniquet = math.ceil(statistics.mean(calcul_tourniquet[1])*10)/10
    temps_sejour.append(temps_sejour_moyen_tourniquet)
    temps_attente.append(temps_attente_moyen_tourniquet)
    moyenne = (temps_sejour_moyen_tourniquet + temps_attente_moyen_tourniquet) / 2
    moyennes.append(math.ceil(moyenne*10)/10)
    print("Soit un temps de séjour moyen de :", temps_sejour_moyen_tourniquet)
    print("Et un temps d'attente moyen de   :", temps_attente_moyen_tourniquet)

print()
print("BILAN :")
print("-------")
print()
print("-" * 66)
print("| Méthode\t | t(séjour)\t | t(attente)\t | moyenne  \t |")
print("-" * 66)
for i in range(len(temps_attente)):
    if i == 0:
        methode = "FIFO"
    else:
        methode = "R.R." + str(i)
    print("| " + methode + "\t\t | " + str(temps_sejour[i]) + "\t\t | " + str(temps_attente[i]) + "\t\t | " + str(moyennes[i]) + "\t\t | ")
print("-" * 66)
print()
