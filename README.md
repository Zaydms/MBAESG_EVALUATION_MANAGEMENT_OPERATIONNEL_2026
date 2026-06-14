# Airbnb Analytics Platform

## Présentation du projet

Ce projet a pour objectif de construire une plateforme analytique autour de données Airbnb.

La plateforme permet d'analyser :

* les logements disponibles ;
* les hôtes ;
* les avis clients ;
* l'impact potentiel des nuits de pleine lune sur les sentiments exprimés dans les avis ;
* des indicateurs métier via un dashboard interactif Streamlit.

Le projet suit une architecture data en couches : **Bronze, Silver, Gold**.

## Stack technique

Le projet utilise les technologies suivantes :

* **Python** : ingestion des données et application Streamlit ;
* **DuckDB** : base analytique locale ;
* **dbt** : transformation SQL, modélisation des données et tests qualité ;
* **Streamlit** : dashboard interactif ;
* **Plotly** : visualisations graphiques ;
* **Git / GitHub** : versioning et collaboration.

## Architecture du projet

```text
Raw files
→ DuckDB
→ dbt Bronze
→ dbt Silver
→ dbt Gold
→ Streamlit Dashboard
```

Structure principale :

```text
MBAESG_EVALUATION_MANAGEMENT_OPERATIONNEL_2026/
├── app/
│   └── streamlit_app.py
├── data/
│   └── raw/
│       ├── hosts.csv
│       ├── listings.csv
│       ├── reviews.csv
│       └── seed_full_moon_dates.csv
├── database/
│   └── airbnb.duckdb
├── dbt_airbnb/
│   ├── models/
│   │   ├── bronze/
│   │   ├── silver/
│   │   ├── gold/
│   │   └── schema.yml
│   └── dbt_project.yml
├── scripts/
│   ├── load_raw_data.py
│   └── check_duckdb_tables.py
├── requirements.txt
└── README.md
```

## Données utilisées

Le projet utilise quatre fichiers sources :

| Fichier                    | Description                         |
| -------------------------- | ----------------------------------- |
| `hosts.csv`                | Informations sur les hôtes Airbnb   |
| `listings.csv`             | Informations sur les logements      |
| `reviews.csv`              | Avis clients et sentiments associés |
| `seed_full_moon_dates.csv` | Dates des nuits de pleine lune      |

## Couches de transformation

### Couche Bronze

La couche Bronze reprend les données brutes chargées dans DuckDB.

Tables principales :

* `bronze_hosts`
* `bronze_listings`
* `bronze_reviews`
* `bronze_full_moon_dates`

Objectif : conserver une représentation proche des fichiers sources.

### Couche Silver

La couche Silver nettoie et standardise les données.

Exemples de traitements :

* conversion des identifiants en entiers ;
* conversion des dates ;
* nettoyage des noms ;
* conversion du prix en valeur numérique ;
* normalisation des sentiments ;
* gestion des sentiments manquants avec la valeur `unknown`.

Tables principales :

* `silver_hosts`
* `silver_listings`
* `silver_reviews`
* `silver_full_moon_dates`

### Couche Gold

La couche Gold contient les tables analytiques finales utilisées par le dashboard.

Tables principales :

* `gold_listings_overview`
* `gold_hosts_analysis`
* `gold_reviews_analysis`
* `gold_full_moon_impact`

## Analyse de l'impact de la pleine lune

L'analyse de la pleine lune ne se limite pas au nombre brut d'avis.

Comme les nuits de pleine lune représentent beaucoup moins de jours que les nuits normales, une comparaison directe des volumes serait peu pertinente.

L'approche retenue consiste à comparer la répartition des sentiments :

* pourcentage d'avis positifs pendant les nuits de pleine lune ;
* pourcentage d'avis neutres pendant les nuits de pleine lune ;
* pourcentage d'avis négatifs pendant les nuits de pleine lune ;
* comparaison avec les mêmes proportions hors nuits de pleine lune.

Cette méthode permet d'observer si les sentiments des avis changent proportionnellement pendant les nuits de pleine lune.

## Installation

Créer un environnement virtuel :

```powershell
python -m venv .venv
```

Activer l'environnement :

```powershell
.\.venv\Scripts\Activate.ps1
```

Installer les dépendances :

```powershell
pip install -r requirements.txt
```

## Ingestion des données

Depuis la racine du projet :

```powershell
python scripts/load_raw_data.py
```

Vérifier les tables DuckDB :

```powershell
python scripts/check_duckdb_tables.py
```

## Exécution dbt

Aller dans le dossier dbt :

```powershell
cd dbt_airbnb
```

Lancer les transformations :

```powershell
dbt run
```

Lancer les tests qualité :

```powershell
dbt test
```

Revenir à la racine :

```powershell
cd ..
```

## Lancement du dashboard Streamlit

Depuis la racine du projet :

```powershell
python -m streamlit run app/streamlit_app.py
```

Le dashboard est ensuite accessible dans le navigateur à l'adresse indiquée par Streamlit, généralement :

```text
http://localhost:8501
```

## Indicateurs du dashboard

Le dashboard Streamlit présente plusieurs indicateurs :

* nombre total de logements ;
* prix moyen des logements ;
* nombre d'hôtes ;
* répartition des logements par type de chambre ;
* prix moyen par type de chambre ;
* top 10 des hôtes par nombre de logements ;
* analyse des sentiments des avis ;
* comparaison des sentiments pendant les nuits de pleine lune et hors nuits de pleine lune.

## Tests qualité

Des tests dbt sont utilisés pour vérifier la qualité des données :

* non-nullité des identifiants ;
* unicité des identifiants principaux ;
* validité des dates ;
* validité des valeurs de sentiment ;
* contrôle des champs essentiels comme le prix, le type de logement et les dates de pleine lune.

## Répartition des tâches

Le projet est réalisé en binôme.

| Membre   | Tâches principales                                             |
| -------- | -------------------------------------------------------------- |
| Membre 1 | Ingestion DuckDB, modèles Bronze/Silver, nettoyage des données |
| Membre 2 | Modèles Gold, dashboard Streamlit, visualisations              |
| Binôme   | Tests dbt, documentation, validation finale, GitHub            |

## Commandes principales

```powershell
python scripts/load_raw_data.py
cd dbt_airbnb
dbt run
dbt test
cd ..
python -m streamlit run app/streamlit_app.py
```

## Conclusion

Ce projet met en place une chaîne analytique complète allant de l'ingestion des données brutes jusqu'à la restitution d'indicateurs métier dans une application interactive.

Il démontre l'utilisation combinée de DuckDB, dbt et Streamlit pour construire une plateforme data locale, structurée et documentée.
