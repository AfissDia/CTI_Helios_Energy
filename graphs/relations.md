# Graphe de renseignement

Exemple public indépendant du cas étudié. Il illustre les références présentes dans le bundle STIX de démonstration.

```mermaid
flowchart LR
    I["Identity<br/>Auteur de la démonstration"]
    A["Indicator<br/>review.invalid"]
    N["Note<br/>Contexte fictif"]
    A -->|created_by_ref| I
    N -->|created_by_ref| I
    N -->|object_refs| A
```

Le graphe ne représente pas une campagne d'attaque. Il montre comment un contexte d'analyse peut être rattaché à un indicateur.
