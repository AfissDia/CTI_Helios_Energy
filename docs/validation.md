# Validation de la démonstration publique

Les contrôles suivants ont été exécutés localement lors de la préparation de cette version publique.

| Contrôle | Résultat |
| --- | --- |
| Jeu CSV et valeurs réservées | Conforme |
| Cohérence des attributs MISP avec le CSV | Conforme |
| Structure, identifiants et références STIX | Conforme |
| Lecture YAML et cohérence de la sélection | Conforme |
| Cas positifs et négatifs de sélection | 4/4 |

## Reproduire les contrôles

Depuis la racine du dépôt :

```bash
python scripts/verifier_exemples.py
```

Le script ne nécessite aucune bibliothèque externe. La lecture YAML a été vérifiée séparément avec PyYAML.

## Limites

Ces tests portent uniquement sur les fichiers de démonstration. La validation structurelle STIX ne remplace pas un validateur officiel du schéma STIX 2.1. L'événement MISP n'a pas été importé dans une instance lors de ces tests. Les quatre cas reproduisent la sélection simple de la règle Sigma en Python ; ils ne prouvent pas son exécution sur un SIEM ou sa compatibilité avec un backend Sigma.

Ces exemples ne contiennent aucune donnée du cas académique et n'ont pas vocation à être utilisés en production.
