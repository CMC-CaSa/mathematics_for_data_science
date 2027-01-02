# P03 : Tour de gobelets

[← Liste des problèmes](../README.md)

**Niveau :** 2 sur 4 · **Technique :** Simulation, maximum · **Lien avec le cours :** Python, listes

## Énoncé

Tu as des gobelets numérotés. Le gobelet `k` mesure `2k − 1` cm de haut. Son fond a une épaisseur de 1 cm. Plus le numéro est grand, plus le gobelet est large.

Tu les poses un par un, ouverture vers le haut, tous centrés au même endroit :

- un gobelet plus petit descend **dans** un gobelet plus grand et se pose sur son fond, à 1 cm au-dessus de la base du grand ;
- un gobelet plus grand se pose **sur le bord** d'un gobelet plus petit ;
- chaque gobelet descend jusqu'au premier obstacle.

Quelle est la hauteur totale de la tour ?

## Entrée

- Ligne 1 : `n` (1 ≤ n ≤ 1 000).
- Ligne 2 : les numéros de 1 à `n`, dans l'ordre où tu poses les gobelets.

## Sortie

La hauteur de la tour en cm.

## Exemples

### Exemple 1

Entrée :

```text
3
3 1 2
```

Sortie :

```text
5
```

Le gobelet 3 (5 cm) est posé au sol. Le gobelet 1 descend dedans et occupe 1 à 2 cm. Le gobelet 2 (3 cm) se pose sur le gobelet 1 et occupe 2 à 5 cm. La tour mesure 5 cm.

### Exemple 2

Entrée :

```text
3
1 2 3
```

Sortie :

```text
9
```

Chaque gobelet se pose sur le bord du précédent : 1 + 3 + 5 = 9 cm.

## Indices

Cherche au moins 15 minutes avant d'ouvrir un indice.

<details><summary>Indice 1</summary>

Pour chaque gobelet posé, retiens la hauteur de sa base.

</details>

<details><summary>Indice 2</summary>

La base du nouveau gobelet est un maximum sur tous les gobelets déjà posés. Chaque gobelet donne une contrainte différente selon sa taille.

</details>

## Tester ta solution

```text
python verifier.py P03 chemin/vers/ta_solution.py
```

## Pour aller plus loin

Pour n = 8, trouve toutes les hauteurs possibles en essayant tous les ordres. Quelles hauteurs entre la plus petite et la plus grande sont impossibles ?

## Références

- **Inspiration :** ICPC World Finals 2025 (Bakou), problème J, *Stacking Cups*. [Énoncés officiels](https://worldfinals.icpc.global/problems/2025/finals/index.html).
- **Différence :** Nous donnons l'ordre et demandons la hauteur. Le problème original va dans l'autre sens : il porte sur le choix d'un ordre.
