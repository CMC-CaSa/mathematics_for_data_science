# P06 : Machine à sous

[← Liste des problèmes](../README.md)

**Niveau :** 2 sur 4 · **Technique :** Dénombrement, espérance · **Lien avec le cours :** Partie 2 : probabilités

## Énoncé

Une machine a `n` roues indépendantes. Chaque roue montre un symbole parmi `k`, tous avec la même probabilité. On gagne si toutes les roues montrent le même symbole.

1. La probabilité de gagner s'écrit 1/X. Calcule l'entier `X`.
2. Calcule l'espérance du nombre de symboles **différents** visibles.

## Entrée

Une ligne : `n k` (1 ≤ n, k ≤ 50).

## Sortie

- Ligne 1 : l'entier `X`, exact.
- Ligne 2 : l'espérance avec 6 décimales.

## Exemples

### Exemple 1

Entrée :

```text
3 2
```

Sortie :

```text
4
1.750000
```

Il y a 8 résultats, dont 2 gagnants : 2/8 = 1/4. On voit 1 symbole dans 2 cas et 2 symboles dans 6 cas : (2 × 1 + 6 × 2) / 8 = 1,75.

### Exemple 2

Entrée :

```text
1 6
```

Sortie :

```text
1
1.000000
```

Avec une seule roue, on gagne toujours et on voit un seul symbole.

## Indices

Cherche au moins 15 minutes avant d'ouvrir un indice.

<details><summary>Indice 1</summary>

Combien y a-t-il de résultats en tout ? Combien sont gagnants ?

</details>

<details><summary>Indice 2</summary>

Pour l'espérance, demande-toi pour **un** symbole donné : quelle est la probabilité qu'il apparaisse au moins une fois ?

</details>

<details><summary>Indice 3</summary>

L'espérance d'une somme est la somme des espérances, même si les variables sont dépendantes.

</details>

## Tester ta solution

```text
python verifier.py P06 chemin/vers/ta_solution.py
```

## Pour aller plus loin

Vérifie tes deux résultats avec une simulation de 100 000 parties pour n = 3 et k = 6.

## Références

- **Inspiration :** ICPC World Finals 2025 (Bakou), problème I, *Slot Machine*. [Énoncés officiels](https://worldfinals.icpc.global/problems/2025/finals/index.html).
- **Différence :** Nous gardons seulement le décor. Le problème original est interactif : il faut tourner les roues pour gagner.
