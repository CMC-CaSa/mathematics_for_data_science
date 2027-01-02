# P10 : La carte abîmée

[← Liste des problèmes](../README.md)

**Niveau :** 3 sur 4 · **Technique :** Système linéaire, graphe · **Lien avec le cours :** Partie 1 : systèmes et rang

## Énoncé

Une carte donne des altitudes dans un tableau de `R` lignes et `C` colonnes. Une règle relie toutes les cases : il existe un nombre par ligne, `a_i`, et un nombre par colonne, `b_j`, tels que l'altitude de chaque case vaut `a_i + b_j`.

Des cases sont effacées (`?`). Les cases lisibles peuvent-elles respecter la règle ? Si oui, combien de cases effacées ont une valeur **certaine** ?

## Entrée

- Ligne 1 : `R C` (1 ≤ R, C ≤ 100).
- `R` lignes suivantes : `C` éléments séparés par un espace, un entier entre 0 et 1 000 ou `?`.

## Sortie

`possible k`, où `k` est le nombre de cases effacées dont la valeur est certaine, ou `impossible`.

## Exemples

### Exemple 1

Entrée :

```text
2 2
1 2
3 ?
```

Sortie :

```text
possible 1
```

De la ligne 1 à la ligne 2, on ajoute toujours 2. La case effacée vaut donc 4.

### Exemple 2

Entrée :

```text
2 2
1 2
3 5
```

Sortie :

```text
impossible
```

L'écart entre les lignes est 2 dans la première colonne, mais 3 dans la deuxième.

### Exemple 3

Entrée :

```text
2 2
1 ?
? 5
```

Sortie :

```text
possible 0
```

Plusieurs choix sont possibles pour les deux cases effacées : aucune n'est certaine.

## Indices

Cherche au moins 15 minutes avant d'ouvrir un indice.

<details><summary>Indice 1</summary>

Les `a_i` ne sont pas uniques : on peut ajouter 1 à tous les `a_i` et enlever 1 à tous les `b_j`.

</details>

<details><summary>Indice 2</summary>

Fixe a₁ = 0. Quelles valeurs peux-tu en déduire de proche en proche ?

</details>

<details><summary>Indice 3</summary>

Vois les lignes et les colonnes comme les sommets d'un graphe. Chaque case lisible relie une ligne et une colonne.

</details>

## Tester ta solution

```text
python verifier.py P10 chemin/vers/ta_solution.py
```

## Pour aller plus loin

Écris le problème sous la forme d'un système linéaire. Retrouve la réponse avec des rangs de matrices (`np.linalg.matrix_rank`) et explique pourquoi cela marche.

## Références

- **Inspiration :** ICPC World Finals 2025 (Bakou), problème K, *Treasure Map*. [Énoncés officiels](https://worldfinals.icpc.global/problems/2025/finals/index.html).
- **Différence :** Nous gardons seulement l'idée mathématique z = a + b, citée dans une solution non officielle. L'histoire, les données et la question sont différentes.
