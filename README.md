# OsteoPredict

[![tests](https://github.com/souhail-elbettachi/osteopredict-django/actions/workflows/tests.yml/badge.svg)](https://github.com/souhail-elbettachi/osteopredict-django/actions/workflows/tests.yml)

Application Django qui estime un risque d'ostéoporose à partir d'un questionnaire, avec un
espace médecin et un espace patient.

> **Projet académique.** Ce n'est pas un dispositif médical et il ne remplace pas un diagnostic.

> Ma version du projet réalisé en équipe avec Ali Nouar et Mohamed Bakkouri.
> Dépôt d'origine : [Ali9104/osteopredict-django](https://github.com/Ali9104/osteopredict-django).
> L'historique Git conserve les commits de chacun.
>
> **Ma partie :** l'interface web (pages médecin et patient, tableaux de bord, questionnaire, résultats,
> styles) et une partie des vues Django.

![Espace médecin avec des patients fictifs](docs/images/espace-medecin.png)

## Fonctionnalités

- **Médecin** : créer ses patients, consulter leurs analyses, rédiger ou modifier un traitement
- **Patient** : répondre au questionnaire, voir ses résultats et l'avis de son médecin
- Quatre modèles au choix : CatBoost (par défaut), XGBoost, Random Forest, régression logistique
- Cloisonnement : un patient ne voit que ses résultats, un médecin que ses patients

## Changements dans cette version

- Contrôle d'accès ajouté aux résultats et aux traitements
- « Aucune maladie » et « aucun médicament » ne sont plus comptés comme des facteurs de risque
- Correction d'une boucle de redirection pour les comptes sans profil
- Base de données, clé secrète et environnement virtuel retirés du dépôt et de son historique
- Tests automatiques et intégration continue

## Installation (Python 3.12 ou plus)

    git clone https://github.com/souhail-elbettachi/osteopredict-django.git
    cd osteopredict-django
    python -m venv .venv
    source .venv/bin/activate        # Windows : .venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

Dans http://127.0.0.1:8000/admin/, créer un « User profile » avec le rôle « Médecin » pour ce
compte. Il peut ensuite ajouter des patients depuis l'application.

En production, définir `DJANGO_DEBUG=0`, `DJANGO_SECRET_KEY` et `DJANGO_ALLOWED_HOSTS`.

## Tests

    python manage.py test

## Limites

- **L'âge domine les prédictions.** Pour un profil de 30 ans sans aucun facteur de risque,
  CatBoost renvoie environ 93 %, contre 40 % pour la régression logistique. Les probabilités
  ne sont donc pas interprétables cliniquement.
- Les modèles viennent d'un jeu de données public Kaggle, sans validation sur des patients réels.
- Le code d'entraînement n'est pas dans ce dépôt : seuls les modèles entraînés sont fournis.
