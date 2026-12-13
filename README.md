# TP4 — Programmation orientée objet en Python

Ce dépôt regroupe trois exercices consacrés à l'héritage, au polymorphisme, au duck typing et aux classes abstraites.

## Contenu

### Exercice 1 — Animaux et duck typing (animaux.py)
- Animal : classe de base.
- Chien, Chat et Vache : redéfinissent parler().
- Robot : ne dérive pas de Animal, mais possède aussi parler() ; il illustre le duck typing.
- faire_parler() : affiche le comportement de chaque objet.

### Exercice 2 — Formes géométriques (formes.py)
- Forme : classe abstraite qui impose aire().
- Cercle, Rectangle et Triangle : calculent leur aire.
- Carre : spécialisation de Rectangle, avec largeur et hauteur égales.
- __str__() : fournit un affichage commun.

### Exercice 3 — Système de paiement (paiements.py)
- Paiement : classe abstraite qui définit payer(montant).
- CarteBancaire, PayPal et Crypto : implémentent cette méthode.
- traiter_paiements() : traite plusieurs moyens sans vérifier leur classe, démontrant le polymorphisme.

**Important :** les paiements sont uniquement simulés à des fins pédagogiques. Aucune transaction réelle n'est effectuée. Aucune API ni configuration externe n'est nécessaire.

## Prérequis

- Python 3.8 ou version ultérieure.
- Aucune bibliothèque externe : uniquement la bibliothèque standard de Python.

Vérifier l'installation :

~~~bash
python --version
~~~

Selon l'installation, utiliser python3 à la place de python.

## Exécuter les exercices

Depuis le dossier racine :

~~~bash
python animaux.py
python formes.py
python paiements.py
~~~

## Lancer les tests automatisés

Les tests utilisent unittest. Depuis la racine du dépôt :

~~~bash
python -m unittest discover -s tests -v
~~~

Pour lancer chaque suite séparément :

~~~bash
python -m unittest discover -s tests -p "test_animaux.py" -v
python -m unittest discover -s tests -p "test_formes.py" -v
python -m unittest discover -s tests -p "test_paiements.py" -v
~~~

## Arborescence

~~~text
TP4/
├── animaux.py
├── formes.py
├── paiements.py
├── README.md
└── tests/
    ├── test_animaux.py
    ├── test_formes.py
    └── test_paiements.py
~~~

## Notions illustrées

- Héritage et spécialisation.
- Redéfinition de méthodes.
- Polymorphisme et duck typing.
- Classes et méthodes abstraites avec abc.
- Validation des entrées et tests unitaires.
