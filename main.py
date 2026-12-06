# LISTES DES FILIERES


filieres = [
    ['1', 'Langues modernes'],
    ['2', 'Sociologie'],
    ['3', 'Histoire et archeologie'],
    ['4', 'Linguistique'],
    ['5', 'Geographie'],
    ['6', 'Anglais'],
    ['7', 'Allemand'],
    ['8', 'Philosophie'],
    ['9', 'Psychologie']
]

filieres1 = [
    ['1', 'Droit'],
    ['2', 'Langues modernes'],
    ['3', 'Sociologie'],
    ['4', 'Histoire et archeologie'],
    ['5', 'Linguistique'],
    ['6', 'Geographie'],
    ['7', 'Anglais'],
    ['8', 'Allemand'],
    ['9', 'Philosophie'],
    ['10', 'Psychologie']
]

filieres2 = [
    ['1', 'MPCI'],
    ['2', 'SVT'],
    ['3', 'Sciences economiques et de gestion'],
    ['4', 'Langues modernes'],
    ['5', 'Sociologie'],
    ['6', 'Histoire et archeologie'],
    ['7', 'Linguistique'],
    ['8', 'Geographie'],
    ['9', 'Anglais'],
    ['10', 'Allemand'],
    ['11', 'Philosophie'],
    ['12', 'Psychologie']
]

filieres3 = [
    ['1', 'Medecine'],
    ['2', 'Pharmacie'],
    ['3', 'Chirurgie dentaire'],
    ['4', 'MPCI'],
    ['5', 'SVT'],
    ['6', 'Sciences economiques et de gestion'],
    ['7', 'Langues modernes'],
    ['8', 'Sociologie'],
    ['9', 'Histoire et archeologie'],
    ['10', 'Linguistique'],
    ['11', 'Geographie'],
    ['12', 'Anglais'],
    ['13', 'Allemand'],
    ['14', 'Philosophie'],
    ['15', 'Psychologie']
]

# CLASSE ETUDIANT

class Etudiant:

    # Constructeur : initialisation des attributs
    def __init__(self):

        self.nom = ""
        self.prenom = ""
        self.age = 0
        self.ine = ""
        self.mot_de_passe = ""

    # Methode de presentation et creation du compte
    def presentation(self):

        self.nom = input("Entrez votre nom : ")
        self.prenom = input("Entrez votre prenom : ")
        self.age = int(input("Entrez votre age : "))

        # Verification de l'age
        if self.age > 23:
            print("Non eligible.")
            return False

        self.ine = input("Entrez l'INE : ")
        self.mot_de_passe = input("Entrez un mot de passe : ")

        print("Compte cree avec succes !")

        return True

    # Methode de connexion au compte
    def compte(self):

        mot_de_passe = input("Entrez votre mot de passe : ")

        # Tant que le mot de passe est incorrect
        while mot_de_passe != self.mot_de_passe:

            print("Mot de passe incorrect.")

            mot_de_passe = input("Veuillez ressayer : ")

        print(
            f"{self.prenom} {self.nom}, "
            "vous etes connecte avec succes."
        )

        return True

# CLASSE CAMPUS QUI HERITE DE ETUDIANT


class campus(Etudiant):

    # Constructeur de la classe fille
    def __init__(self):

        # Initialisation des attributs de la classe mere
        super().__init__()

        # Attributs propres a la classe campus
        self.bac = 0
        self.serie = ""
        self.notes = {}
        self.filiere = []
        self.choix_filiere = []

    # MISE A JOUR DU COMPTE
   

    def mettre_a_jour_compte(self):

        # Saisie de la moyenne au bac
        self.bac = float(input("Entrez la moyenne du bac : "))

        while self.bac <= 0 or self.bac > 20:

            self.bac = float(
                input("Entrez une moyenne correcte : ")
            )

        # Saisie de la serie
        self.serie = input(
            "Entrez la serie du bac (A, D, C ou E) : "
        ).upper()

        while self.serie not in ['A', 'D', 'C', 'E']:

            self.serie = input(
                "Serie incorrecte. Ressayez : "
            ).upper()

        print("Informations du bac enregistrees.")

    # SAISIE DES NOTES

    def matieres(self):

        matieres = [
            "Maths",
            "Physique-Chimie",
            "SVT",
            "Francais",
            "Anglais"
        ]

        # Enregistrement des notes dans un dictionnaire
        for matiere in matieres:

            note = float(
                input(f"Entrez votre note en {matiere} : ")
            )

            while note < 0 or note > 20:

                note = float(
                    input(f"Note incorrecte. Entrez la note en {matiere} : ")
                )

            self.notes[matiere] = note

    # DETERMINATION DES FILIERES ELIGIBLES

    def eligible(self):

        # Serie A et moyenne inferieure a 13
        if self.serie == 'A':

            if self.bac < 13:
                self.filiere = filieres

            else:
                self.filiere = filieres1

        # Autres series
        else:

            if self.bac < 13:
                self.filiere = filieres2

            else:
                self.filiere = filieres3

        return self.filiere

    # INSCRIPTION AUX FILIERES

    def inscription(self, filiere):

        self.choix_filiere = []

        # Liste pour eviter les choix repetes
        numeros_utilises = []

        print("\nVous devez obligatoirement faire 9 choix.")

        # Boucle pour effectuer les 9 choix
        for i in range(9):

            numero_choix = i + 1

            choix = int(
                input(
                    f"Entrez le numero de la filiere "
                    f"pour le {numero_choix}e choix : "
                )
            )

            # Verification du numero et des doublons
            while (
                choix < 1
                or choix > len(filiere)
                or choix in numeros_utilises
            ):

                if choix in numeros_utilises:
                    print("Cette filiere est deja choisie.")

                else:
                    print("Numero de filiere incorrect.")

                choix = int(
                    input("Entrez un autre numero : ")
                )

            # Enregistrement du numero choisi
            numeros_utilises.append(choix)

            # Recuperation de la filiere
            nom_filiere = filiere[choix - 1][1]

            # Enregistrement du choix avec son rang
            self.choix_filiere.append([
                f"{numero_choix}e choix",
                choix,
                nom_filiere
            ])

        return self.choix_filiere


    # AFFICHAGE DES CHOIX


    def afficher_choix(self):

        print("\nVoici la liste de vos choix :\n")

        for choix in self.choix_filiere:

            print(
                choix[0],
                "- Numero :", choix[1],
                "- Filiere :", choix[2]
            )

            print("----------------------------------")

    # MODIFICATION DES CHOIX

    def modification(self):

        # Affichage des choix actuels
        self.afficher_choix()

        rang = int(
            input(
                "\nEntrez le rang du choix a modifier (1 a 9) : "
            )
        )

        while rang < 1 or rang > 9:

            rang = int(
                input("Entrez un rang compris entre 1 et 9 : ")
            )

        # Affichage des filieres disponibles
        print("\nListe des filieres disponibles :")

        for f in self.filiere:
            print(f)

        # Saisie du nouveau choix
        nouveau = int(
            input("\nEntrez le numero de la nouvelle filiere : ")
        )

        while nouveau < 1 or nouveau > len(self.filiere):

            nouveau = int(
                input("Numero incorrect. Ressayez : ")
            )

        # Verification que la filiere n'est pas deja choisie
        while any(
            choix[1] == nouveau and choix[0] != f"{rang}e choix"
            for choix in self.choix_filiere
        ):

            print("Cette filiere est deja choisie.")

            nouveau = int(
                input("Choisissez une autre filiere : ")
            )

            while nouveau < 1 or nouveau > len(self.filiere):

                nouveau = int(
                    input("Numero incorrect. Ressayez : ")
                )

        # Remplacement de l'ancien choix
        self.choix_filiere[rang - 1] = [
            f"{rang}e choix",
            nouveau,
            self.filiere[nouveau - 1][1]
        ]

        print("\nModification effectuee avec succes !")

        self.afficher_choix()

    # METHODE PRINCIPALE : DEMARRAGE DU PROGRAMME


    def demarrer(self):

        # 1. Presentation et creation du compte
        resultat = self.presentation()

        # Si l'etudiant n'est pas eligible, on arrete
        if not resultat:
            return

        # 2. Connexion
        connexion = self.compte()

        if not connexion:
            return

        # 3. Mise a jour du compte
        self.mettre_a_jour_compte()

        # 4. Saisie des notes
        self.matieres()

        # 5. Determination des filieres accessibles
        filiere = self.eligible()

        print("\nVoici les filieres auxquelles vous etes eligible :\n")

        for f in filiere:
            print(f)

        # 6. Inscription
        self.inscription(filiere)

        # 7. Affichage des choix
        self.afficher_choix()

        # 8. Possibilite de modifier les choix
        reponse = input(
            "\nVoulez-vous modifier un choix ? (oui/non) : "
        ).lower()

        if reponse == "oui":

            self.modification()

        print("\nOperation terminee. Merci !")


# PROGRAMME PRINCIPAL


etudiant1 = campus()

# Un seul appel pour executer tout le programme
etudiant1.demarrer()
