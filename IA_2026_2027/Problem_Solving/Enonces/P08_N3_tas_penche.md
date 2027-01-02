# P08 : Le tas penché

[← Liste des problèmes](../README.md)

**Niveau :** 3 sur 4 · **Technique :** Arbre binaire, tas · **Lien avec le cours :** Python, structures de données

## Énoncé

Un *tas penché* est un arbre binaire. Pour insérer une valeur `x` dans un arbre :

1. si l'arbre est vide, `x` devient une feuille ;
2. si `x` est plus petit que la racine, `x` devient la nouvelle racine et l'ancien arbre devient son **fils gauche** ;
3. sinon, on échange les fils gauche et droit de la racine, puis on insère `x` dans le nouveau fils **gauche**.

Insère les valeurs dans l'ordre donné, puis affiche l'arbre en parcours préfixe : racine, sous-arbre gauche, sous-arbre droit.

## Entrée

- Ligne 1 : `n` (1 ≤ n ≤ 2 000).
- Ligne 2 : les entiers de 1 à `n`, dans l'ordre d'insertion.

## Sortie

Les `n` valeurs en parcours préfixe, séparées par un espace.

## Exemples

### Exemple 1

Entrée :

```text
3
1 2 3
```

Sortie :

```text
1 3 2
```

1 devient la racine et 2 son fils gauche. Pour insérer 3, on échange : 2 passe à droite et 3 va à gauche.

### Exemple 2

Entrée :

```text
4
2 1 4 3
```

Sortie :

```text
1 2 3 4
```

1 devient la racine, avec 2 à gauche. Puis 4 va à gauche et 2 passe à droite. Enfin, on échange de nouveau : 2 revient à gauche et reçoit 3, et 4 passe à droite.

## Indices

Cherche au moins 15 minutes avant d'ouvrir un indice.

<details><summary>Indice 1</summary>

Dessine l'arbre après chaque insertion pour un petit exemple.

</details>

<details><summary>Indice 2</summary>

Écris une fonction récursive `inserer(arbre, x)` qui renvoie le nouvel arbre.

</details>

<details><summary>Indice 3</summary>

Un arbre peut être profond : pense à la limite de récursion de Python ou utilise une boucle.

</details>

## Tester ta solution

```text
python verifier.py P08 chemin/vers/ta_solution.py
```

## Pour aller plus loin

Ajoute la suppression du minimum, puis trie une liste avec ton tas. Compare le temps avec `heapq`.

## Références

- **Inspiration :** ICPC World Finals 2025 (Bakou), problème A, *A-Skew-ed Reasoning*. [Énoncés officiels](https://worldfinals.icpc.global/problems/2025/finals/index.html).
- **Différence :** Nous construisons l'arbre à partir des insertions. Le problème original va dans l'autre sens : retrouver les insertions à partir de l'arbre.
- **Problème ou document proche :** [D. Sleator et R. Tarjan, Self-Adjusting Heaps, SIAM Journal on Computing 15(1), 1986, p. 52-69](https://www.cs.cmu.edu/~sleator/papers/Adjusting-Heaps.htm) : article qui présente le tas penché.
