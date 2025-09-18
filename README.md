# Audit Qualitatif de l'Application Web

## Projet : Tests Fonctionnels Automatiques
**Date :** 16/09/2025  
**Enseignant :** Mohamed BAH – batobad@yahoo.fr  
**Application testée :** Mini application de gestion (ex : gestion de dashboard et ajout d’items)

---

## Stratégie de test

1. **Priorisation des cas :**
   - **Login / Authentification :** Critique pour la sécurité et l’accès à l’application.
   - **Dashboard / Navigation :** Vérification que les pages sont accessibles après login.
   - **Formulaires d’ajout/modification :** Vérification que les données sont correctement enregistrées.
   - **Affichage des données :** S’assurer que les items ajoutés apparaissent correctement.

2. **Scénarios testés :**
   - Connexion avec identifiants corrects / incorrects.
   - Vérification du bouton "Ajouter" sur le dashboard.
   - Ajout d’un item via le formulaire `/add` avec données valides.
   - Gestion des erreurs de formulaire (champs vides, format incorrect).

---

## Bugs découverts pendant les tests

1. **Bouton “Ajouter” non détecté dans certaines conditions**
   - Cause : chargement trop lent de la page ou ID incorrect.
   - Solution : utilisation de `WebDriverWait` pour attendre la présence de l’élément.

2. **Formulaire d’ajout d’item non trouvé**
   - Cause : interface non actualisée ou mauvais sélecteur.
   - Solution : attendre que l’URL `/add` soit chargée avant d’interagir avec le formulaire.

> *(Vous pouvez ajouter ici des captures d’écran des messages d’erreur ou des tests réussis.)*

---

## Instructions pour exécuter la suite de tests

1. **Pré-requis :**
   - Python 3.10+
   - Chrome installé
   - pip installé

2. **Installation des dépendances :**
```bash
pip install -r requirements.txt
