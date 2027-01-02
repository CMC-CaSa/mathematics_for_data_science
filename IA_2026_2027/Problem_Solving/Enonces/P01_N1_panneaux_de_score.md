# P01 : Panneaux de score

[← Liste des problèmes](../README.md)

**Niveau :** 1 sur 4 · **Technique :** Comptage, dictionnaires · **Lien avec le cours :** Partie 2 : effectifs

## Énoncé

Un club affiche le score de son équipe avec des panneaux. Chaque panneau porte un seul chiffre. Un panneau `6` retourné sert aussi de `9` : on n'achète donc jamais de panneau `9`.

Le club connaît la liste des scores qu'il pourra devoir afficher. Il n'affiche qu'**un seul score à la fois**. Combien de panneaux de chaque chiffre doit-il acheter, au minimum ?

## Entrée

- Ligne 1 : `n`, le nombre de scores (1 ≤ n ≤ 2 000).
- `n` lignes suivantes : un score, entier entre 0 et 10⁹.

## Sortie

Pour chaque chiffre de 0 à 8, dans l'ordre croissant, une ligne avec le chiffre et le nombre de panneaux. N'écris pas les chiffres inutiles.

## Exemples

### Exemple 1

Entrée :

```text
3
96
100
61
```

Sortie :

```text
0 2
1 1
6 2
```

Pour 96, il faut deux panneaux `6` (l'un est retourné). Pour 100, il faut un `1` et deux `0`.

### Exemple 2

Entrée :

```text
2
7
77
```

Sortie :

```text
7 2
```

Le score 77 demande deux panneaux `7`. Cela suffit aussi pour le score 7.

## Indices

Cherche au moins 15 minutes avant d'ouvrir un indice.

<details><summary>Indice 1</summary>

Traite un score seul : combien de fois chaque chiffre apparaît-il ?

</details>

<details><summary>Indice 2</summary>

Entre deux scores, faut-il additionner les besoins ou garder le plus grand ?

</details>

## Tester ta solution

```text
python verifier.py P01 chemin/vers/ta_solution.py
```

## Pour aller plus loin

Les scores possibles sont maintenant toutes les sommes de paniers à 1, 2 ou 3 points, jusqu'à 500 points. Trouve les panneaux nécessaires sans recevoir la liste.

## Références

- **Inspiration :** ICPC World Finals 2025 (Bakou), problème H, *Score Values*. [Énoncés officiels](https://worldfinals.icpc.global/problems/2025/finals/index.html).
- **Différence :** Nous donnons la liste des scores. Dans le problème original, il faut d'abord trouver quels scores sont possibles.
