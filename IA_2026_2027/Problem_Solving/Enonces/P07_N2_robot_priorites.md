# P07 : Robot aux priorités secrètes

[← Liste des problèmes](../README.md)

**Niveau :** 2 sur 4 · **Technique :** Permutations, simulation · **Lien avec le cours :** Partie 2 : dénombrement

## Énoncé

Un robot se déplace sur une grille. Il possède un ordre secret des quatre directions `N` (haut), `S` (bas), `E` (droite) et `O` (gauche). À chaque étape, il prend la **première** direction de son ordre qui mène à une case libre de la grille.

Tu as retrouvé le journal de ses déplacements. Combien d'ordres sont compatibles avec ce journal ?

## Entrée

- Ligne 1 : `R C`, les nombres de lignes et de colonnes (1 ≤ R, C ≤ 30).
- `R` lignes suivantes : la grille, avec `.` pour une case libre et `#` pour un mur.
- Ligne suivante : la ligne et la colonne de départ, numérotées à partir de 1.
- Dernière ligne : le journal, entre 1 et 5 000 lettres. Il ne traverse jamais un mur et ne sort jamais de la grille.

## Sortie

- Ligne 1 : le nombre d'ordres compatibles.
- Ligne 2, seulement si ce nombre n'est pas 0 : le premier ordre compatible dans l'ordre alphabétique.

## Exemples

### Exemple 1

Entrée :

```text
2 3
...
.#.
1 1
EE
```

Sortie :

```text
8
ENOS
```

Au départ, `S` et `E` sont possibles : `E` passe donc avant `S`. Sur la deuxième case, `O` et `E` sont possibles : `E` passe avant `O`. Cela laisse 8 ordres sur 24.

### Exemple 2

Entrée :

```text
1 3
...
1 1
EOE
```

Sortie :

```text
12
NOES
```

Sur la case du milieu, le robot choisit `O`. L'ordre alphabétique place `ENOS` en premier, mais il ferait choisir `E`. Il faut donc `O` avant `E`.

## Indices

Cherche au moins 15 minutes avant d'ouvrir un indice.

<details><summary>Indice 1</summary>

Combien existe-t-il d'ordres possibles en tout ? Peut-on tous les essayer ?

</details>

<details><summary>Indice 2</summary>

`itertools.permutations` donne tous les ordres. Simule le robot pour chacun.

</details>

## Tester ta solution

```text
python verifier.py P07 chemin/vers/ta_solution.py
```

## Pour aller plus loin

L'ordre du robot peut maintenant changer entre deux déplacements. Trouve le plus petit nombre de changements. C'est l'idée du problème original.

## Références

- **Inspiration :** ICPC World Finals 2025 (Bakou), problème D, *Buggy Rover*. [Énoncés officiels](https://worldfinals.icpc.global/problems/2025/finals/index.html).
- **Différence :** Ici l'ordre du robot ne change jamais. Dans le problème original, il peut changer et on cherche le plus petit nombre de changements.
