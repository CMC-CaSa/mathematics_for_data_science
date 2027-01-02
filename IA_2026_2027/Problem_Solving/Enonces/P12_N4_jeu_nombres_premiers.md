# P12 : Le jeu des nombres premiers

[← Liste des problèmes](../README.md)

**Niveau :** 4 sur 4 · **Technique :** Théorie des jeux, mémoïsation · **Lien avec le cours :** Arithmétique, Python

## Énoncé

Deux joueurs jouent avec les entiers de 1 à `n`. Un pion est posé sur le nombre `s`, qui est donc déjà utilisé. À son tour, un joueur **multiplie ou divise** le nombre actuel par un nombre premier. Le résultat doit être un entier entre 1 et `n` qui n'a **jamais été utilisé**. Le pion va sur ce nombre.

Le joueur qui ne peut plus jouer perd. Les deux joueurs jouent parfaitement. Qui gagne ?

## Entrée

Une ligne : `n s` (1 ≤ s ≤ n ≤ 16).

## Sortie

`premier` si le joueur qui commence gagne, sinon `second`.

## Exemples

### Exemple 1

Entrée :

```text
3 1
```

Sortie :

```text
premier
```

Le premier joueur va sur 2 ou sur 3. Le second est bloqué, car 1 est déjà utilisé.

### Exemple 2

Entrée :

```text
3 2
```

Sortie :

```text
second
```

Le premier doit aller sur 1, puis le second va sur 3. Le premier est bloqué.

## Indices

Cherche au moins 15 minutes avant d'ouvrir un indice.

<details><summary>Indice 1</summary>

Une position est gagnante s'il existe un coup vers une position perdante pour l'adversaire.

</details>

<details><summary>Indice 2</summary>

Une position est formée du nombre actuel **et** de l'ensemble des nombres utilisés.

</details>

<details><summary>Indice 3</summary>

Un ensemble de 16 nombres se code avec un seul entier, bit par bit. Pense à `functools.lru_cache`.

</details>

## Tester ta solution

```text
python verifier.py P12 chemin/vers/ta_solution.py
```

## Pour aller plus loin

Pour n jusqu'à 1 000, la recherche complète est impossible. Utilise ce théorème : le premier joueur gagne exactement quand `s` appartient à **tous** les couplages maximums du graphe. Fais le lien avec le problème 11.

## Références

- **Inspiration :** ICPC World Finals 2025 (Bakou), problème B, *Blackboard Game*. [Énoncés officiels](https://worldfinals.icpc.global/problems/2025/finals/index.html).
- **Différence :** Ici le nombre de départ est donné et `n` est petit. Dans le problème original, il faut décider s'il vaut mieux jouer en premier ou en second, et donner un premier coup gagnant.
- **Problème ou document proche :** [Carnegie Mellon University, notes de cours sur le jeu Undirected Vertex Geography](https://www.math.cmu.edu/~af1p/Teaching/Combinatorics/F03/Class32.pdf) : même type de jeu sur un graphe, et théorème utilisé dans le défi.
