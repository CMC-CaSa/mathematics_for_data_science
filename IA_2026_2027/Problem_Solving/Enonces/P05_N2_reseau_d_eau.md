# P05 : Réseau d'eau

[← Liste des problèmes](../README.md)

**Niveau :** 2 sur 4 · **Technique :** Graphe orienté, pourcentages · **Lien avec le cours :** Partie 1 : produit de matrices

## Énoncé

Une station de pompage, la station 1, produit 100 % de l'eau. Des conduites transportent une partie de l'eau d'une station vers une autre station ou vers un réservoir. Le reste est perdu.

Quel pourcentage de l'eau produite arrive dans chaque réservoir ? Quel pourcentage est perdu ?

## Entrée

- Ligne 1 : `S R M`, les nombres de stations, de réservoirs et de conduites (1 ≤ S ≤ 300, 1 ≤ R ≤ 20, 0 ≤ M ≤ 1 200).
- `M` lignes suivantes : `u v p`. La conduite envoie `p` % de l'eau de la station `u` vers `v` (1 ≤ p ≤ 100).

Les stations sont numérotées de 1 à `S`, les réservoirs de `S + 1` à `S + R`. On a toujours `u < v`. Pour chaque station, la somme des `p` ne dépasse pas 100.

## Sortie

`R` lignes : le pourcentage reçu par chaque réservoir, dans l'ordre. Puis une ligne : le pourcentage perdu. Écris 6 décimales.

## Exemples

### Exemple 1

Entrée :

```text
2 2 4
1 2 50
1 3 30
2 3 40
2 4 60
```

Sortie :

```text
50.000000
30.000000
20.000000
```

La station 2 reçoit 50 %. Le réservoir 3 reçoit 30 + 50 × 0,4 = 50 %. Le réservoir 4 reçoit 50 × 0,6 = 30 %. Il manque 20 %.

### Exemple 2

Entrée :

```text
1 1 1
1 2 100
```

Sortie :

```text
100.000000
0.000000
```

Toute l'eau arrive dans le réservoir.

## Indices

Cherche au moins 15 minutes avant d'ouvrir un indice.

<details><summary>Indice 1</summary>

Comme u < v, dans quel ordre peut-on traiter les stations ?

</details>

<details><summary>Indice 2</summary>

Quand on traite une station, toute l'eau qu'elle reçoit doit déjà être connue.

</details>

## Tester ta solution

```text
python verifier.py P05 chemin/vers/ta_solution.py
```

## Pour aller plus loin

Écris le réseau sous la forme d'une matrice A. Montre que la réponse se lit dans I + A + A² + … et vérifie avec NumPy.

## Références

- **Inspiration :** ICPC World Finals 2025 (Bakou), problème C, *Bride of Pipe Stream*. [Énoncés officiels](https://worldfinals.icpc.global/problems/2025/finals/index.html).
- **Différence :** Ici le réseau est fixe et on calcule les débits. Dans le problème original, on choisit les réglages pour servir au mieux le réservoir le moins rempli.
