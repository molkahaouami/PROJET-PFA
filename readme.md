# 📊 Analyse des Données de Ventes E-Commerce

## 📌 Description du projet

Ce projet consiste à développer un script Python permettant d’automatiser l’analyse des données de ventes d’une entreprise e-commerce.

L’objectif est de remplacer l’utilisation d’un fichier Excel classique par une solution plus performante basée sur Python.

Le script utilise :

* pandas pour le traitement des données
* matplotlib pour la visualisation graphique

---

## 🎯 Fonctionnalités

✔ Génération automatique d’un fichier CSV (`ventes.csv`)
✔ Calcul du chiffre d’affaires brut (CA Brut)
✔ Application des remises (%)
✔ Calcul du chiffre d’affaires net (CA Net)
✔ Calcul de la TVA (20%)
✔ Calcul du chiffre d’affaires TTC
✔ Statistiques globales (total, moyenne, médiane…)
✔ Identification du produit le plus rentable
✔ Export des résultats vers un fichier (`resultats_final.csv`)
✔ Génération de graphiques (optionnel)

---

## 📁 Structure du projet

```
Projet PFA/
│
├── ventes.py                # Script principal
├── ventes.csv              # Données source
├── resultats_final.csv     # Résultats calculés
├── analyse_ventes.png      # Graphiques générés
└── README.md               # Documentation du projet
```

---

## ⚙️ Installation

### 1. Installer Python

Assurez-vous d’avoir Python installé (version 3.x)

### 2. Installer les dépendances

Dans le terminal :

```bash
pip install pandas matplotlib
```

---

## ▶️ Utilisation

Lancer le script avec :

```bash
py ventes.py
```

Ensuite :

* Le fichier `ventes.csv` sera généré
* Les calculs seront effectués automatiquement
* Les résultats seront affichés dans le terminal
* Le fichier `resultats_final.csv` sera créé

Optionnel :

* Vous pouvez générer des graphiques en répondant **Oui**

---

## 📊 Exemple de données

```
ID,Prix,Quantite,Remise
101,15.0,3,10
102,25.0,2,5
103,10.0,5,0
```

---

## 📈 Graphiques

Le script peut générer :

* CA Net par produit
* Comparaison CA Brut vs CA Net
* Répartition des remises
* TVA par produit

Les graphiques sont sauvegardés sous forme d’image (`analyse_ventes.png`).

---

## 🧠 Technologies utilisées

* Python
* pandas
* matplotlib

---

## 🚀 Améliorations possibles

* Lecture de fichiers Excel (.xlsx)
* Interface graphique (Django ou Streamlit)
* Tableau de bord interactif
* Filtrage dynamique des données
* Connexion à une base de données

---

## 👨‍💻 Auteur

Projet réalisé par Molka Haouami.

---

## ✅ Conclusion

Ce projet permet de :

* Automatiser l’analyse des ventes
* Gagner du temps
* Réduire les erreurs humaines
* Visualiser efficacement les données

---
