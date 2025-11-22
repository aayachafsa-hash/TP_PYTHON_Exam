#exercice 1 --------------------------------------------------------------------------------------------------------
import random
#1
def valeurs_uniques(liste):
    liste_unique = []
    for element in liste:
        if element not in liste_unique:
            liste_unique.append(element)
    return liste_unique

#2
def transformer_tuple(liste):
    tuple_liste = tuple(liste)

    somme = sum(tuple_liste)
    minimum = min(tuple_liste)
    maximum = max(tuple_liste)
    moyenne = somme / len(tuple_liste) if len(tuple_liste) > 0 else 0

    print(f"Tuple : {tuple_liste}")
    print(f"Somme : {somme}")
    print(f"Minimum : {minimum}")
    print(f"Maximum : {maximum}")
    print(f"Moyenne : {moyenne:.2f}")

#3
liste1 = [1, 4, 6 ,7]
liste2 = [random.randint(1, 10) for _ in range(len(liste1))]
def somme_element_par_element(liste1, liste2):
    if len(liste1) != len(liste2):
        raise ValueError("Les listes doivent avoir la même longueur.")

    resultat = []
    for i in range(len(liste1)):
        resultat.append(liste1[i] + liste2[i])

    return resultat

#4
def cinq_plus_grandes(liste):
    if len(liste) < 5:
        return liste.copy()  

    copie = liste.copy()
    cinq_max = []

    for _ in range(5):
        max_val = max(copie)      
        cinq_max.append(max_val)  
        copie.remove(max_val)    

    return cinq_max

#5
def valeurs_croissantes(liste):
    if len(liste) <= 1:
        return liste.copy()

    # Compréhension de liste
    result = [liste[0]]  
    for i in range(1, len(liste)):
        if liste[i] > liste[i-1]:
            result.append(liste[i])

    return result

#6
def sous_liste_triee_longueur_3(liste):
    if len(liste) < 3:
        return False

    for i in range(len(liste) - 2):  # On s'arrête à len(liste)-3 pour pouvoir accéder à i+2
        if liste[i] <= liste[i+1] and liste[i+1] <= liste[i+2]:
            return True

    return False

#7
def est_palindrome(liste):
    gauche = 0
    droite = len(liste) - 1

    while gauche < droite:
        if liste[gauche] != liste[droite]:
            return False
        gauche += 1
        droite -= 1

    return True

#exercice 2 ------------------------------------------------------------------------------------------------------

etudiants = {
    1: {"nom": "Alice", "notes": [15, 18, 14]},
    2: {"nom": "Bob", "notes": [12, 10, 16]},
    3: {"nom": "Charlie", "notes": [19, 17, 18]},
    4: {"nom": "Diana", "notes": [8, 9, 10]},
}
#2
def ajouter_etudiant(id_etudiant, nom, notes):
    if id_etudiant in etudiants:
        print(f"L'étudiant avec l'ID {id_etudiant} existe déjà.")
        return
    etudiants[id_etudiant] = {"nom": nom, "notes": notes}
    print(f"Étudiant {nom} (ID: {id_etudiant}) ajouté avec succès.")

def modifier_etudiant(id_etudiant, nouveau_nom=None, nouvelles_notes=None):
    if id_etudiant not in etudiants:
        print(f"L'étudiant avec l'ID {id_etudiant} n'existe pas.")
        return

    if nouveau_nom is not None:
        etudiants[id_etudiant]["nom"] = nouveau_nom
    if nouvelles_notes is not None:
        etudiants[id_etudiant]["notes"] = nouvelles_notes

    print(f"Informations de l'étudiant {id_etudiant} mises à jour.")

def supprimer_etudiant(id_etudiant):
    if id_etudiant not in etudiants:
        print(f"L'étudiant avec l'ID {id_etudiant} n'existe pas.")
        return

    nom_supprime = etudiants[id_etudiant]["nom"]
    del etudiants[id_etudiant]
    print(f"Étudiant {nom_supprime} (ID: {id_etudiant}) supprimé avec succès.")


#3
def calculer_moyenne(notes):
    if len(notes) == 0:
        return 0.0
    return sum(notes) / len(notes)

def calculer_moyennes_tous_etudiants():
    print("\n--- Moyennes des étudiants ---")
    for id_etudiant, info in etudiants.items():
        moyenne = calculer_moyenne(info["notes"])
        print(f"{info['nom']} (ID: {id_etudiant}): Moyenne = {moyenne:.2f}")
#4
def etudiants_avec_bonne_moyenne(seuil=14):
    etudiants_selectionnes = {}
    for id_etudiant, info in etudiants.items():
        moyenne = calculer_moyenne(info["notes"])
        if moyenne >= seuil:
            etudiants_selectionnes[id_etudiant] = info.copy() # Copie pour ne pas modifier l'original
    return etudiants_selectionnes
#5
def creer_dictionnaire_inverse():
    dict_inverse = {}
    for id_etudiant, info in etudiants.items():
        moyenne = calculer_moyenne(info["notes"])
        # Arrondir la moyenne pour éviter les problèmes
        moyenne_arrondie = round(moyenne, 2)
        if moyenne_arrondie not in dict_inverse:
            dict_inverse[moyenne_arrondie] = []
        dict_inverse[moyenne_arrondie].append(info["nom"])
    return dict_inverse
#6
def detecter_notes_dupliquees():
    etudiants_avec_dupliques = []
    for id_etudiant, info in etudiants.items():
        notes = info["notes"]
        # Convertir la liste en ensemble pour obtenir les valeurs uniques
        notes_uniques = set(notes)
        # Si la longueur de l'ensemble est inférieure à la longueur de la liste, il y a des doublons
        if len(notes_uniques) < len(notes):
            etudiants_avec_dupliques.append((id_etudiant, info["nom"], notes))
    return etudiants_avec_dupliques

#7
def trier_etudiants(critere="nom"):
    liste_tri = []
    for id_etudiant, info in etudiants.items():
        moyenne = calculer_moyenne(info["notes"])
        nb_notes = len(info["notes"])
        if critere == "nom":
            cle_tri = info["nom"]
        elif critere == "moyenne":
            cle_tri = moyenne
        elif critere == "nombre_de_notes":
            cle_tri = nb_notes
        else:
            print(f"Critère '{critere}' non reconnu. Utilisation du tri par nom.")
            cle_tri = info["nom"]
        liste_tri.append((cle_tri, id_etudiant, info))

    
    liste_tri.sort(key=lambda x: x[0])

    print(f"\n--- Étudiants triés par {critere} ---")
    for cle, id_etudiant, info in liste_tri:
        moyenne = calculer_moyenne(info["notes"])
        print(f"{info['nom']} (ID: {id_etudiant}) - Moyenne: {moyenne:.2f} - Notes: {len(info['notes'])}")

#8
def detecter_progression():
    etudiants_progresses = []
    for id_etudiant, info in etudiants.items():
        notes = info["notes"]
        if len(notes) < 2:
            continue  # Pas assez de notes

        moyenne_globale = calculer_moyenne(notes)
        # Calcul de la moyenne des 2 dernières notes
        moyenne_dernieres = calculer_moyenne(notes[-2:]) 

        if moyenne_dernieres > moyenne_globale:
            etudiants_progresses.append((id_etudiant, info["nom"], moyenne_globale, moyenne_dernieres))

    return etudiants_progresses
#9
def fusionner_dictionnaires(dict1, dict2):
    dict_fusionne = dict1.copy()  # Commencer par une copie du premier dictionnaire

    for id_etudiant, info2 in dict2.items():
        if id_etudiant not in dict_fusionne:
            dict_fusionne[id_etudiant] = info2.copy()
        else:
            moyenne1 = calculer_moyenne(dict_fusionne[id_etudiant]["notes"])
            moyenne2 = calculer_moyenne(info2["notes"])

            if moyenne2 > moyenne1:
                # La moyenne de l'étudiant de dict2 est plus élevée, on le remplace
                dict_fusionne[id_etudiant] = info2.copy()

    return dict_fusionne



    
#exercice 3 ---------------------------------------------------------------------------------------------

import time

def afficher_info(func): #Q5
    """Décorateur qui affiche le temps d'exécution et le nombre de paramètres transmis."""
    def wrapper(*args, **kwargs):
        start_time = time.time()

        result = func(*args, **kwargs)

        end_time = time.time()
        execution_time = end_time - start_time

        nb_params_positionnels = len(args)
        nb_params_nommes = len(kwargs)
        total_params = nb_params_positionnels + nb_params_nommes

        print(f"Temps d'exécution : {execution_time:.6f} secondes")
        print(f"Nombre de paramètres transmis : {total_params}")
        print(f"Arguments positionnels : {args}")
        print(f"Arguments nommés : {kwargs}")

        return result
    return wrapper

@afficher_info
def analyser(*nums, arrondi=False, **options):#Q1
    """Analyse une liste de nombres selon les options spécifiées."""
    #---Q2
    if len(nums) == 0:
        raise ValueError("Aucun nombre n'a été passé à la fonction analyser.")

    #---Q4
    if "strict_positive" in options and options["strict_positive"]:
        for num in nums:
            if num <= 0:
                raise ValueError(f"Le nombre {num} est inférieur ou égal à 0. L'option 'strict_positive' est activée.")

    #---Q3
    if "unique" in options and options["unique"]:
        nums = list(set(nums))

    #---Q6 Appliquer la fonction personnalisée si demandée
    if "func" in options and callable(options["func"]):
        # Appliquer la fonction à chaque élément de nums
        nums = [options["func"](x) for x in nums]

    resultats = {}

    # Option 'somme'
    if "somme" in options and options["somme"]:
        somme = sum(nums)
        if arrondi:
            somme = round(somme)
        resultats["somme"] = somme

    # Option 'moyenne'
    if "moyenne" in options and options["moyenne"]:
        moyenne = sum(nums) / len(nums)
        if arrondi:
            moyenne = round(moyenne)
        resultats["moyenne"] = moyenne

    # Option 'tri'
    if "tri" in options and options["tri"]:
        liste_triee = sorted(nums)
        if arrondi:
            liste_triee = [round(x) for x in liste_triee]
        resultats["tri"] = liste_triee

    return resultats

# exercice 4 ---------------------------------------------------------------------------------

import os
import datetime
import re
from collections import Counter

# --- Question 1 : Audit initial de l'arborescence ---
def audit_arborescence(dossier_source="archives"):
    # Ouvrir le fichier de rapport en mode écriture
    with open("audit_arborescence.txt", "w", encoding="utf-8") as rapport:
        # Parcourir le dossier source et ses sous-dossiers de manière récursive
        for repertoire_actuel, sous_repertoires, fichiers in os.walk(dossier_source):
            for nom_fichier in fichiers:
                # Construire le chemin absolu du fichier
                chemin_absolu = os.path.join(repertoire_actuel, nom_fichier)
                try:
                    # Obtenir la taille du fichier en octets
                    taille_octets = os.path.getsize(chemin_absolu)
                    # Convertir en kilo-octets (ko)
                    taille_ko = taille_octets / 1024

                    # Obtenir la date de dernière modification
                    timestamp_modif = os.path.getmtime(chemin_absolu)
                    date_modif = datetime.datetime.fromtimestamp(timestamp_modif).strftime("%Y-%m-%d %H:%M:%S")

                    # Écrire les informations dans le rapport
                    ligne_rapport = f"Chemin: {chemin_absolu} | Taille: {taille_ko:.2f} ko | Date de modification: {date_modif}\n"
                    rapport.write(ligne_rapport)

                except OSError as e:
                    # En cas d'erreur (ex: accès refusé), écrire une erreur dans le rapport
                    rapport.write(f"Erreur lors de l'accès à {chemin_absolu}: {e}\n")

    print("Audit de l'arborescence terminé. Rapport généré : audit_arborescence.txt")

# --- Question 2 : Traitement et normalisation des fichiers texte

def nettoyer_fichier_texte(chemin_fichier):
    try:
        # Lire le contenu du fichier
        with open(chemin_fichier, "r", encoding="utf-8") as f:
            contenu = f.read()

        # On utilise splitlines() pour obtenir une liste des lignes, puis on filtre les lignes non vides
        lignes = [ligne.rstrip('\n\r') for ligne in contenu.splitlines() if ligne.strip()]
        # Rejoindre les lignes nettoyées
        contenu_nettoye = '\n'.join(lignes)

        # Convertir tout en minuscules
        contenu_nettoye = contenu_nettoye.lower()

        # On utilise une expression régulière pour remplacer tout ce qui n'est pas ASCII par un espace
        contenu_nettoye = re.sub(r'[^\x00-\x7F]+', ' ', contenu_nettoye)

        return contenu_nettoye

    except FileNotFoundError:
        print(f"Le fichier {chemin_fichier} n'a pas été trouvé.")
        return None
    except Exception as e:
        print(f"Une erreur s'est produite lors du nettoyage de {chemin_fichier}: {e}")
        return None

def traiter_tous_les_fichiers_texte(dossier_source="archives", dossier_destination="cleaned"):
    # Créer le dossier de destination s'il n'existe pas
    os.makedirs(dossier_destination, exist_ok=True)

    # Générer un rapport
    with open("rapport_textes.txt", "w", encoding="utf-8") as rapport:
        # Parcourir le dossier source
        for repertoire_actuel, sous_repertoires, fichiers in os.walk(dossier_source):
            for nom_fichier in fichiers:
                if nom_fichier.endswith(".txt"):  # Ne traiter que les fichiers .txt
                    chemin_absolu = os.path.join(repertoire_actuel, nom_fichier)
                    print(f"Traitement du fichier : {chemin_absolu}")

                    # Nettoyer le contenu
                    contenu_nettoye = nettoyer_fichier_texte(chemin_absolu)
                    if contenu_nettoye is None:
                        continue  # Passer au fichier suivant en cas d'erreur

                    # Calculer les statistiques
                    nombre_lignes = len(contenu_nettoye.splitlines())
                    nombre_mots = len(contenu_nettoye.split())
                    longueur_max_ligne = max(len(ligne) for ligne in contenu_nettoye.splitlines()) if contenu_nettoye else 0

                    # Écrire les statistiques dans le rapport
                    rapport.write(f"Fichier: {nom_fichier}\n")
                    rapport.write(f"  Nombre de lignes: {nombre_lignes}\n")
                    rapport.write(f"  Nombre total de mots: {nombre_mots}\n")
                    rapport.write(f"  Longueur maximale d'une ligne: {longueur_max_ligne}\n")
                    rapport.write("-" * 50 + "\n")

                    # Sauvegarder le contenu nettoyé
                    nom_fichier_nettoye = f"cleaned_{nom_fichier}"
                    chemin_destination = os.path.join(dossier_destination, nom_fichier_nettoye)
                    with open(chemin_destination, "w", encoding="utf-8") as f_dest:
                        f_dest.write(contenu_nettoye)

    print("Traitement des fichiers texte terminé.")

# --- Question 3 : Analyse lexicale approfondie 

def analyser_grimoire():
    try:
        # Lire le contenu du fichier grimoire.txt
        with open("grimoire.txt", "r", encoding="utf-8") as f:
            contenu = f.read()

        # On remplace tout ce qui n'est pas une lettre ou un espace par un espace
        contenu_net = re.sub(r'[^a-zA-Z\s]', ' ', contenu)
        contenu_net = contenu_net.lower()

        mots = contenu_net.split()

        # Calculer la fréquence de chaque mot
        frequence_mots = Counter(mots) #crée un dictionnaire où les clés sont les mots et les valeurs sont leurs fréquences.

        # Identifier les 50 mots les plus fréquents
        top_50_mots = frequence_mots.most_common(50)

        # Identifier les mots apparaissant dans au moins 70% des lignes
        # On doit d'abord compter combien de fois chaque mot apparaît dans chaque ligne
        lignes = contenu.splitlines()
        nb_lignes_total = len(lignes)
        seuil_lignes = int(nb_lignes_total * 0.7)

        mots_par_ligne = {}
        for i, ligne in enumerate(lignes):
            mots_ligne = re.sub(r'[^a-zA-Z\s]', ' ', ligne).lower().split()
            for mot in set(mots_ligne):  # j'utilise set pour éviter de compter plusieurs fois le même mot dans une ligne
                if mot not in mots_par_ligne:
                    mots_par_ligne[mot] = []
                mots_par_ligne[mot].append(i)  # Stocker le numéro de la ligne où le mot apparaît

        mots_70_percent = [mot for mot, lignes_apparition in mots_par_ligne.items() if len(lignes_apparition) >= seuil_lignes]

        # Identifier les mots n'apparaissant qu'une seule fois
        mots_uniques = [mot for mot, freq in frequence_mots.items() if freq == 1]

        # Identifier les mots palindromes
        palindromes = [mot for mot in set(mots) if len(mot) > 1 and mot == mot[::-1]]

        # Enregistrer les résultats dans un fichier
        with open("analyse_grimoire.txt", "w", encoding="utf-8") as rapport:
            rapport.write("=== ANALYSE LEXICALE DU GRIMOIRE ===\n\n")

            rapport.write("1. Fréquence de chaque mot :\n")
            for mot, freq in sorted(frequence_mots.items()):
                rapport.write(f"  {mot}: {freq}\n")

            rapport.write("\n2. Les 50 mots les plus fréquents :\n")
            for mot, freq in top_50_mots:
                rapport.write(f"  {mot}: {freq}\n")

            rapport.write(f"\n3. Mots apparaissant dans au moins 70% des lignes ({seuil_lignes}/{nb_lignes_total}) :\n")
            for mot in sorted(mots_70_percent):
                rapport.write(f"  {mot}\n")

            rapport.write(f"\n4. Mots n'apparaissant qu'une seule fois :\n")
            for mot in sorted(mots_uniques):
                rapport.write(f"  {mot}\n")

            rapport.write(f"\n5. Mots palindromes :\n")
            for mot in sorted(palindromes):
                rapport.write(f"  {mot}\n")

        print("Analyse lexicale terminée. Résultats enregistrés : analyse_grimoire.txt")

    except FileNotFoundError:
        print("Le fichier grimoire.txt n'a pas été trouvé.")
    except Exception as e:
        print(f"Une erreur s'est produite lors de l'analyse : {e}")

