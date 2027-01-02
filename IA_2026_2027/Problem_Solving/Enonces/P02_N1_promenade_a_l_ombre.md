# P02 : Promenade à l'ombre

[← Liste des problèmes](../README.md)

**Niveau :** 1 sur 4 · **Technique :** Tri, fusion d'intervalles · **Lien avec le cours :** Partie 2 : probabilité d'une union

## Énoncé

Une avenue de Casablanca est une ligne droite de longueur `L` mètres. Des immeubles projettent des ombres sur le trottoir. L'ombre `i` couvre la zone de `a` à `b`. Les ombres peuvent se chevaucher.

Calcule la longueur totale à l'ombre, puis la longueur de la plus longue zone continue au soleil.

## Entrée

- Ligne 1 : `L` (1 ≤ L ≤ 10⁶).
- Ligne 2 : `n`, le nombre d'ombres (0 ≤ n ≤ 2 000).
- `n` lignes suivantes : deux entiers `a b` (0 ≤ a < b ≤ L).

## Sortie

Deux entiers sur une ligne : la longueur à l'ombre et la plus longue zone au soleil.

## Exemples

### Exemple 1

Entrée :

```text
20
3
2 6
4 9
15 18
```

Sortie :

```text
10 6
```

Les deux premières ombres se chevauchent et couvrent 2 à 9, soit 7 m. Avec la troisième : 10 m. La plus longue zone au soleil va de 9 à 15.

### Exemple 2

Entrée :

```text
10
0
```

Sortie :

```text
0 10
```

Il n'y a aucune ombre.

## Indices

Cherche au moins 15 minutes avant d'ouvrir un indice.

<details><summary>Indice 1</summary>

Trie les ombres par leur début.

</details>

<details><summary>Indice 2</summary>

Garde la position la plus lointaine déjà couverte. Que se passe-t-il si la prochaine ombre commence après ?

</details>

## Tester ta solution

```text
python verifier.py P02 chemin/vers/ta_solution.py
```

## Pour aller plus loin

Un marcheur est placé au hasard sur l'avenue. Estime par simulation la probabilité qu'il soit à l'ombre et compare-la à ta réponse.

## Références

- **Inspiration :** ICPC World Finals 2025 (Bakou), problème L, *Walking on Sunshine*. [Énoncés officiels](https://worldfinals.icpc.global/problems/2025/finals/index.html).
- **Différence :** Nous gardons seulement la technique, la fusion d'intervalles. L'histoire et la géométrie sont différentes.
- **Problème ou document proche :** [LeetCode 56, Merge Intervals](https://leetcode.com/problems/merge-intervals/) : même technique de fusion d'intervalles.
