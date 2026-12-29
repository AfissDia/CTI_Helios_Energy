# Graphe de renseignement CTI

![Graphe STIX enrichi de démonstration](graphe_cti_enrichi.png)

Ce dossier de triage est entièrement fictif et indépendant du cas académique. Il montre comment un analyste peut rattacher trois observations de formation à des indicateurs, puis consigner sa conclusion dans un rapport. Aucun incident réel ni caractère malveillant n'est établi.

## Composition

Le [bundle STIX 2.1](../examples/stix_bundle_enrichi.json) contient 17 objets, dont 3 relations `based-on`. Le graphe représente 14 objets sous forme de nœuds, ainsi qu'une sélection de liens. Certaines références redondantes sont volontairement masquées pour améliorer la lisibilité.

| Couleur | Objet | Rôle |
| --- | --- | --- |
| Bleu | Report, Grouping | Synthèse et regroupement du dossier |
| Gris | Identity | Auteur de la démonstration |
| Jaune | Note | Conclusion et contexte d'analyse |
| Rose | Indicator | Marqueurs fictifs de confiance 0 |
| Violet | Observed Data | Relevés de formation |
| Vert | Domain Name, IPv4 Address, File | Observables représentés |

Les flèches suivent les références et relations contenues dans le bundle. Le trait pointillé distingue la note de contexte ; il ne signifie pas qu'une menace a été confirmée.

## Reproduction

Depuis la racine du dépôt, avec Python 3.9 ou supérieur :

```bash
python scripts/generer_graphe_cti.py
```

Graphviz (commande `dot`) est nécessaire uniquement pour régénérer le PNG. Le script contrôle les identifiants, les références internes, les valeurs réseau réservées et les relations attendues, puis génère la source DOT. La [sortie locale des contrôles](../evidence/validation_graphe_cti.txt) est disponible.

Ces contrôles structurels ne remplacent pas une validation complète avec un validateur STIX 2.1. Les données ne sont pas destinées à une intégration dans un SIEM ou une plateforme de renseignement en production.
