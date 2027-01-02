# P11 : Le café des chats

[← Liste des problèmes](../README.md)

**Niveau :** 3 sur 4 · **Technique :** Couplage biparti · **Lien avec le cours :** Partie 1 : matrices 0/1

## Énoncé

Un café a `m` coussins et `n` chats. Chaque chat accepte seulement certains coussins. Un coussin reçoit au plus un chat.

Peut-on installer tous les chats ? Sinon, combien peut-on en installer au maximum ?

## Entrée

- Ligne 1 : `n m` (1 ≤ n ≤ 200, 1 ≤ m ≤ 205).
- `n` lignes suivantes : `k`, puis les numéros des `k` coussins acceptés par ce chat (1 ≤ k ≤ m).

## Sortie

`oui` ou `non`, puis le nombre maximum de chats installés, sur une ligne.

## Exemples

### Exemple 1

Entrée :

```text
3 3
2 1 2
1 1
2 2 3
```

Sortie :

```text
oui 3
```

Le chat 2 prend le coussin 1, le chat 1 prend le 2 et le chat 3 prend le 3.

### Exemple 2

Entrée :

```text
3 3
1 1
1 1
3 1 2 3
```

Sortie :

```text
non 2
```

Les chats 1 et 2 veulent tous les deux seulement le coussin 1.

## Indices

Cherche au moins 15 minutes avant d'ouvrir un indice.

<details><summary>Indice 1</summary>

Donner à chaque chat le premier coussin libre ne marche pas toujours. Trouve un contre-exemple.

</details>

<details><summary>Indice 2</summary>

Si le coussin voulu est occupé, le chat qui l'occupe peut-il aller ailleurs ?

</details>

<details><summary>Indice 3</summary>

Cherche *couplage maximum* et *chemin augmentant*.

</details>

## Tester ta solution

```text
python verifier.py P11 chemin/vers/ta_solution.py
```

## Pour aller plus loin

Chaque chat donne une note à chaque coussin. Maximise la somme des notes et compare avec `scipy.optimize.linear_sum_assignment`.

## Références

- **Inspiration :** ICPC World Finals 2025 (Bakou), problème F, *Herding Cats*. [Énoncés officiels](https://worldfinals.icpc.global/problems/2025/finals/index.html).
- **Différence :** Ici chaque chat choisit parmi des places. Dans le problème original, on range des pots de plantes et chaque chat a une position imposée.
- **Problème ou document proche :** [CSES 1696, School Dance](https://cses.fi/problemset/task/1696) : même question de couplage maximum, avec des danseurs.
