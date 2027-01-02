# P09 : Livraisons entre villes

[← Liste des problèmes](../README.md)

**Niveau :** 3 sur 4 · **Technique :** Union-find · **Lien avec le cours :** Partie 2 : combinaisons

## Énoncé

Au départ, aucune ville n'est reliée. On ouvre des routes, une par une. Deux villes sont *connectées* si on peut aller de l'une à l'autre en suivant des routes.

Après chaque ouverture, combien y a-t-il de paires de villes connectées ?

## Entrée

- Ligne 1 : `N M` (2 ≤ N ≤ 20 000, 1 ≤ M ≤ 18 000).
- `M` lignes suivantes : deux villes différentes `a b`, entre 1 et `N`. Une même route peut apparaître deux fois.

## Sortie

`M` lignes : le nombre de paires connectées après chaque route.

## Exemples

### Exemple 1

Entrée :

```text
4 4
1 2
3 4
2 3
1 4
```

Sortie :

```text
1
2
6
6
```

Après deux routes, on a deux groupes de 2 villes, soit 2 paires. La troisième route les réunit : 4 villes, soit 6 paires. La dernière ne change rien.

### Exemple 2

Entrée :

```text
3 2
1 2
2 1
```

Sortie :

```text
1
1
```

La deuxième route existe déjà.

## Indices

Cherche au moins 15 minutes avant d'ouvrir un indice.

<details><summary>Indice 1</summary>

Combien de paires y a-t-il dans un groupe de g villes ?

</details>

<details><summary>Indice 2</summary>

Si une route réunit deux groupes de tailles a et b, combien de **nouvelles** paires apparaissent ?

</details>

<details><summary>Indice 3</summary>

Tout recalculer après chaque route est trop lent. Cherche la structure *union-find*.

</details>

## Tester ta solution

```text
python verifier.py P09 chemin/vers/ta_solution.py
```

## Pour aller plus loin

Les routes sont maintenant fermées une par une. Donne le nombre de paires après chaque fermeture. Indice : lis les opérations à l'envers.

## Références

- **Inspiration :** ICPC World Finals 2025 (Bakou), problème E, *Delivery Service*. [Énoncés officiels](https://worldfinals.icpc.global/problems/2025/finals/index.html).
- **Différence :** Ici chaque route relie directement deux villes. Dans le problème original, les liens dépendent des rencontres entre livreurs.
- **Problème ou document proche :** [CSES 1676, Road Construction](https://cses.fi/problemset/task/1676) : problème classique proche, lui aussi sur les groupes de villes après chaque route.
