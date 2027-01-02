# P04 : Fossé à altitude constante

[← Liste des problèmes](../README.md)

**Niveau :** 2 sur 4 · **Technique :** Géométrie, interpolation linéaire · **Lien avec le cours :** Partie 1 : vecteurs

## Énoncé

Un terrain triangulaire est plat mais incliné. On connaît la position `x y` et l'altitude `z` de ses trois sommets. On creuse un fossé en suivant exactement l'altitude `h`.

Quelle est la longueur du fossé, mesurée sur la carte (avec `x` et `y` seulement) ?

## Entrée

- 3 lignes : trois entiers `x y z` entre −1 000 et 1 000. Les trois altitudes sont différentes et les points `x y` ne sont pas alignés.
- Ligne 4 : l'entier `h` (−1 000 ≤ h ≤ 1 000).

## Sortie

La longueur avec 6 décimales, ou `aucun` si aucun point du terrain n'est à l'altitude `h`. Si le fossé touche un seul sommet, la longueur est `0.000000`.

## Exemples

### Exemple 1

Entrée :

```text
0 0 0
4 0 4
0 4 2
2
```

Sortie :

```text
4.472136
```

Le fossé va du sommet (0, 4) au point (2, 0) : √(2² + 4²) ≈ 4,472136.

### Exemple 2

Entrée :

```text
0 0 0
4 0 4
0 4 2
9
```

Sortie :

```text
aucun
```

Le point le plus haut est à l'altitude 4.

## Indices

Cherche au moins 15 minutes avant d'ouvrir un indice.

<details><summary>Indice 1</summary>

Sur un côté du triangle, l'altitude varie de façon linéaire.

</details>

<details><summary>Indice 2</summary>

Trie les sommets par altitude. Le côté qui relie le plus bas au plus haut contient toujours un bout du fossé.

</details>

## Tester ta solution

```text
python verifier.py P04 chemin/vers/ta_solution.py
```

## Pour aller plus loin

Le terrain est formé de plusieurs triangles. Calcule la longueur totale de la ligne d'altitude `h`, sans compter deux fois un côté partagé.

## Références

- **Inspiration :** ICPC World Finals 2025 (Bakou), problème G, *Lava Moat*. [Énoncés officiels](https://worldfinals.icpc.global/problems/2025/finals/index.html).
- **Différence :** Nous traitons un seul triangle et une altitude donnée. Le problème original demande le fossé le plus court à travers un terrain entier.
