# Graphe de renseignement

Exemple public indépendant du cas étudié. Il illustre les références présentes dans le bundle STIX de démonstration.

![Relations STIX de démonstration](graphe_renseignement_demo.png)

Le graphe ne représente pas une campagne d'attaque. Il montre comment un contexte d'analyse peut être rattaché à un indicateur.

## Régénérer les visuels

Les sources Graphviz sont disponibles dans ce dossier. Avec Graphviz installé, depuis la racine du dépôt :

```bash
dot -Tpng graphs/graphe_renseignement_demo.dot -o graphs/graphe_renseignement_demo.png
dot -Tpng graphs/flux_cti.dot -o graphs/flux_cti.png
```
