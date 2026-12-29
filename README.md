# Cyber Threat Intelligence

![MISP](https://img.shields.io/badge/MISP-Threat_Intelligence-1766A7?style=flat-square) ![STIX](https://img.shields.io/badge/STIX-2.1-6750A4?style=flat-square) ![Sigma](https://img.shields.io/badge/Sigma-Detection-DB8A24?style=flat-square) ![MITRE ATT&CK](https://img.shields.io/badge/MITRE-ATT%26CK-C6474C?style=flat-square) ![Python](https://img.shields.io/badge/Python-Analysis-3776AB?style=flat-square) ![SOC](https://img.shields.io/badge/SOC-Blue_Team-147D73?style=flat-square)

Projet académique réalisé dans le cadre du Mastère Cybersécurité à La Plateforme_. Cette version publique présente ma démarche de travail sans diffuser les données ni les supports pédagogiques du cas d'étude.

## Contexte

Le projet portait sur l'analyse d'un incident de sécurité à partir d'indicateurs techniques, de journaux et d'alertes SIEM. L'objectif était de transformer ces informations en renseignement exploitable par une équipe SOC.

## Travaux réalisés

- Triage des indicateurs de compromission (IOC), analyse de leur pertinence et de leur niveau de confiance.
- Reconstitution d'une chronologie à partir des alertes et des éléments disponibles.
- Organisation des indicateurs dans MISP et export des données.
- Structuration du renseignement au format STIX 2.1 et représentation des relations sous forme de graphe.
- Rédaction de règles Sigma expérimentales, conversion en requêtes et vérifications locales.
- Contribution à la synthèse technique, à l'analyse des risques et aux recommandations de partage du renseignement.

Les livrables détaillés du cas académique restent privés. Les exemples ci-dessous ont été créés indépendamment pour ce portfolio : ils ne constituent ni des preuves du cas original ni des résultats d'une investigation réelle.

## Démarche

![Démarche CTI](graphs/flux_cti.png)

## Graphe de renseignement

![Graphe STIX de démonstration](graphs/graphe_renseignement_demo.png)

Ce graphe représente les trois objets du [bundle STIX de démonstration](examples/stix_bundle.json) et leurs références. Il utilise un domaine fictif, sans reprendre les données du cas académique.

## Exemple public

| Ressource | Contenu |
| --- | --- |
| [Méthode d'analyse](docs/methodologie.md) | Qualification, corrélation, partage et limites |
| [Jeu de données de démonstration](examples/indicateurs.csv) | Indicateurs fictifs sur des valeurs réservées |
| [Événement MISP](examples/misp_event.json) | Exemple de capitalisation d'indicateurs |
| [Bundle STIX 2.1](examples/stix_bundle.json) | Objets et références d'un exemple fictif |
| [Règle Sigma](examples/sigma_review.yml) | Détection expérimentale d'un événement applicatif de formation |
| [Graphe de renseignement](graphs/relations.md) | Liens entre les objets de démonstration |
| [Validation locale](docs/validation.md) | Vérifications reproductibles et limites |
| [Résultat des contrôles](evidence/validation_locale.txt) | Sortie réelle des vérifications Python de la démonstration |

Pour exécuter les vérifications, avec Python 3 et depuis la racine du dépôt :

```bash
python scripts/verifier_exemples.py
```

## Graphe de renseignement

![Graphe de renseignement CTI](graphs/graphe_cti_enrichi.png)

Représentation de 17 objets STIX 2.1 et de leurs relations
à partir d'un scénario de démonstration fictif.

[Documentation du graphe](graphs/graphe_cti_enrichi.md)


## Outils et technologies

MISP, STIX 2.1, Sigma, MITRE ATT&CK, Python, JSON, CSV, YAML, Git.

## Périmètre de publication

Aucun journal brut, indicateur du cas d'étude, document pédagogique, export original ou support de soutenance n'est inclus. Les exemples sont exclusivement destinés à illustrer des méthodes de travail ; ils ne sont pas à injecter dans un système de protection en production.

**Auteur du portfolio :** Afiss DIA

Projet académique collectif ; ce dépôt présente uniquement le travail de présentation du portfolio et les compétences mobilisées.
