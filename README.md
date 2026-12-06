# Modèle d'inscription universitaire en Python

## Présentation du projet

Ce projet consiste à développer une simulation d'un processus d'inscription universitaire en Python, en utilisant exclusivement une approche basée sur la **Programmation Orientée Objet (POO)**.

L'objectif est de reproduire le parcours d'un étudiant, depuis la création de son compte jusqu'à la sélection de ses filières de formation, tout en mettant en pratique les concepts fondamentaux de la POO.

Le programme permet de gérer les informations personnelles, l'authentification, les données du baccalauréat, les notes, les conditions d'éligibilité ainsi que les choix de filières.

## Fonctionnalités

Le programme propose les fonctionnalités suivantes :

### 1. Gestion du compte étudiant
- Saisie des informations personnelles : nom, prénom et âge.
- Enregistrement du numéro INE.
- Création d'un mot de passe.
- Authentification de l'étudiant.
- Vérification des informations du compte.

### 2. Mise à jour des informations
- Saisie des informations relatives au baccalauréat.
- Enregistrement de la série du baccalauréat.
- Saisie de la moyenne obtenue.

### 3. Gestion des notes
- Saisie des notes dans les différentes matières.
- Organisation des notes pour faciliter leur exploitation.

### 4. Vérification de l'éligibilité
- Analyse du profil de l'étudiant.
- Vérification de la série du baccalauréat.
- Vérification de la moyenne obtenue.
- Détermination des filières accessibles selon les conditions définies dans le programme.

### 5. Sélection des filières
- Affichage des filières accessibles.
- Sélection obligatoire de 9 filières.
- Vérification de la validité des choix.
- Prévention des doublons.
- Enregistrement des filières sélectionnées.

### 6. Modification des choix
- Possibilité de modifier une filière déjà sélectionnée.
- Vérification de la validité du nouveau choix.
- Prévention de la sélection d'une même filière plusieurs fois.

## Architecture et organisation du programme

Le programme est organisé autour de deux classes principales.

### Classe `Etudiant`

Cette classe représente un étudiant et centralise les informations relatives à son compte.

Elle contient notamment les méthodes suivantes :

- `__init__()` : initialisation des attributs de l'étudiant.
- `presentation()` : saisie des informations personnelles.
- `compte()` : gestion de l'authentification de l'étudiant.

### Classe `campus`

Cette classe hérite de la classe `Etudiant`.

Elle complète les fonctionnalités de la classe mère avec les opérations nécessaires au processus d'inscription universitaire.

Ses principales méthodes sont :

- `Mettre_a_jour_compte()` : mise à jour des informations du compte et du baccalauréat.
- `matieres()` : saisie et organisation des notes.
- `eligible()` : vérification de l'éligibilité et détermination des filières accessibles.
- `inscription()` : sélection des 9 filières.
- `afficher_choix()` : affichage des filières sélectionnées.
- `modification()` : modification d'un choix de filière.
- `demarrer()` : coordination des différentes étapes du processus d'inscription.

## Concepts de programmation utilisés

Ce projet permet de mettre en pratique plusieurs concepts fondamentaux de la Programmation Orientée Objet.

### 1. Classes et objets
Création des classes `Etudiant` et `campus`, puis instanciation d'un objet pour représenter un étudiant.

### 2. Constructeur
Utilisation de la méthode spéciale `__init__()` pour initialiser les attributs des objets.

### 3. Héritage
La classe `campus` hérite de la classe `Etudiant` afin de réutiliser ses attributs et ses méthodes.

### 4. Encapsulation et gestion des attributs
Utilisation des attributs d'instance avec `self` pour stocker et gérer les informations propres à chaque objet.

### 5. Réutilisation avec `super()`
Utilisation de `super()` pour appeler le constructeur de la classe mère et faciliter l'initialisation de la classe fille.

### 6. Méthodes d'instance
Organisation des différentes fonctionnalités dans des méthodes appartenant aux classes.

### 7. Structures conditionnelles
Utilisation de `if`, `elif` et `else` pour contrôler les conditions d'admissibilité et la validité des choix.

### 8. Boucles
Utilisation des boucles pour gérer les saisies répétées, les notes et la sélection des filières.

### 9. Structures de données
Utilisation des listes et des dictionnaires pour stocker et manipuler les informations des étudiants.

### 10. Organisation du programme
Utilisation de la méthode `demarrer()` pour coordonner les différentes opérations et simplifier l'exécution du programme.

## Technologies utilisées

- **Langage :** Python 3
- **Paradigme :** Programmation Orientée Objet (POO)
- **Environnement :** Terminal / Invite de commandes

## Installation et exécution

### 1. Cloner le dépôt

```bash
git clone https://github.com/Mohamine226/model-campus-faso.git
```

### 2. Accéder au dossier

```bash
cd model-campus-faso
```

### 3. Exécuter le programme

```bash
python main.py
```

## Exemple d'utilisation

L'exécution du programme commence par la création d'un objet de la classe `campus`, suivie de l'appel de la méthode principale `demarrer()`.

```python
etudiant1 = campus()
etudiant1.demarrer()
```

Cette méthode coordonne les différentes étapes du processus :

1. Création du compte étudiant.
2. Authentification.
3. Mise à jour des informations du compte.
4. Saisie des notes.
5. Vérification de l'éligibilité.
6. Sélection des filières.
7. Affichage et modification des choix.

L'utilisateur suit ainsi un parcours organisé sans avoir à appeler manuellement chaque méthode.

## Objectif pédagogique

Ce projet a été réalisé dans le cadre de mon apprentissage de Python et de la Programmation Orientée Objet.

Il vise notamment à :

- Comprendre le fonctionnement des classes et des objets.
- Maîtriser les mécanismes d'héritage.
- Apprendre à organiser un programme à l'aide de méthodes.
- Comprendre la gestion des attributs et des constructeurs.
- Appliquer les structures conditionnelles et les boucles dans un programme orienté objet.
- Développer une simulation concrète d'un système de gestion des inscriptions universitaires.

## Auteur

**Mohamine Gnambre**

Étudiant en informatique appliquée – Génie logiciel et systèmes réseaux.

GitHub : [Mohamine226](https://github.com/Mohamine226)

Dépôt du projet : [model-campus-faso](https://github.com/Mohamine226/model-campus-faso)

---

**Note :** Ce projet est une simulation pédagogique indépendante destinée à l'apprentissage et à la mise en pratique des concepts de la Programmation Orientée Objet en Python.