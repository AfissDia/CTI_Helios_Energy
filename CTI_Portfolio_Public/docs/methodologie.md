# Méthode d'analyse CTI

## 1. Collecte et triage

Recenser les éléments disponibles, conserver leur provenance et vérifier leur format. Un indicateur seul ne suffit pas pour conclure à une compromission. Il faut apprécier son contexte, sa fraîcheur et sa fiabilité.

## 2. Corrélation

Rapprocher les événements par horodatage, hôte et identifiant pertinent. Construire une chronologie et séparer les observations confirmées des hypothèses. Les incohérences doivent être documentées.

## 3. Capitalisation avec MISP

Regrouper les attributs dans un événement et compléter leurs commentaires et leur contexte. Les attributs destinés à la détection doivent être distingués des éléments uniquement informatifs. Appliquer le périmètre de diffusion convenu.

## 4. Échange avec STIX

Représenter les informations sous forme d'objets identifiés et de relations explicites. Contrôler les références, les types, les dates et les patterns avant tout échange.

## 5. Détection

Transformer les observations pertinentes en hypothèses de détection. Rédiger des règles Sigma, identifier les sources de journaux attendues et prévoir des cas positifs et négatifs. La qualification d'une règle nécessite également des essais sur le moteur de recherche cible et des données représentatives.

## 6. Restitution

Préparer une synthèse pour le SOC : faits observés, hypothèses, niveau de confiance, risques, limites et recommandations. MITRE ATT&CK peut faciliter le classement des comportements confirmés, sans servir à lui seul de preuve d'attribution.

## Diffusion

L'accès aux éléments d'un cas d'étude ne vaut pas autorisation de publication. Les informations originales et leurs dérivés restent dans le dépôt privé. La démonstration publique utilise des données nouvelles, sans lien avec le cas académique.
