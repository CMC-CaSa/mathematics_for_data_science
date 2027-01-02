# Problem Solving : 12 défis

[← Année 2026/2027](../README.md)

12 problèmes de programmation pour t'entraîner, du plus simple au plus difficile. Chacun s'inspire d'un problème de la finale mondiale ICPC 2025, un concours de programmation entre universités.

**Ces énoncés sont nouveaux et plus simples.** Ce ne sont ni des copies ni des traductions des problèmes ICPC. Chaque page indique le problème d'origine et ce qui change.

## Les problèmes

| N° | Niveau | Problème | Technique | Lien avec le cours | Inspiré de (ICPC 2025) |
|---|---|---|---|---|---|
| P01 | 1 | [Panneaux de score](Enonces/P01_N1_panneaux_de_score.md) | Comptage, dictionnaires | Partie 2 : effectifs | H, *Score Values* |
| P02 | 1 | [Promenade à l'ombre](Enonces/P02_N1_promenade_a_l_ombre.md) | Tri, fusion d'intervalles | Partie 2 : probabilité d'une union | L, *Walking on Sunshine* |
| P03 | 2 | [Tour de gobelets](Enonces/P03_N2_tour_de_gobelets.md) | Simulation, maximum | Python, listes | J, *Stacking Cups* |
| P04 | 2 | [Fossé à altitude constante](Enonces/P04_N2_fosse_altitude_constante.md) | Géométrie, interpolation linéaire | Partie 1 : vecteurs | G, *Lava Moat* |
| P05 | 2 | [Réseau d'eau](Enonces/P05_N2_reseau_d_eau.md) | Graphe orienté, pourcentages | Partie 1 : produit de matrices | C, *Bride of Pipe Stream* |
| P06 | 2 | [Machine à sous](Enonces/P06_N2_machine_a_sous.md) | Dénombrement, espérance | Partie 2 : probabilités | I, *Slot Machine* |
| P07 | 2 | [Robot aux priorités secrètes](Enonces/P07_N2_robot_priorites.md) | Permutations, simulation | Partie 2 : dénombrement | D, *Buggy Rover* |
| P08 | 3 | [Le tas penché](Enonces/P08_N3_tas_penche.md) | Arbre binaire, tas | Python, structures de données | A, *A-Skew-ed Reasoning* |
| P09 | 3 | [Livraisons entre villes](Enonces/P09_N3_livraisons.md) | Union-find | Partie 2 : combinaisons | E, *Delivery Service* |
| P10 | 3 | [La carte abîmée](Enonces/P10_N3_carte_abimee.md) | Système linéaire, graphe | Partie 1 : systèmes et rang | K, *Treasure Map* |
| P11 | 3 | [Le café des chats](Enonces/P11_N3_cafe_des_chats.md) | Couplage biparti | Partie 1 : matrices 0/1 | F, *Herding Cats* |
| P12 | 4 | [Le jeu des nombres premiers](Enonces/P12_N4_jeu_nombres_premiers.md) | Théorie des jeux, mémoïsation | Arithmétique, Python | B, *Blackboard Game* |

**Niveaux :** 1 = application directe · 2 = plusieurs étapes · 3 = une structure ou un algorithme à découvrir · 4 = défi.

## Comment travailler

1. **Comprends :** refais les exemples à la main.
2. **Commence simple :** écris une solution correcte, même lente.
3. **Teste :** utilise `verifier.py`.
4. **Améliore :** quel calcul est répété ? Une structure de données peut-elle l'éviter ?
5. **Explique :** note la complexité de ta solution, par exemple O(n log n).

## Tester ta solution

Ta solution lit l'entrée au clavier et affiche la réponse, sans autre texte. Exemple de départ :

```python
n = int(input())
valeurs = list(map(int, input().split()))
print(sum(valeurs))
```

Depuis ce dossier, lance :

```text
python verifier.py P01 chemin/vers/ta_solution.py
```

Le programme affiche `OK`, `FAUX`, `TROP LENT` ou `ERREUR PYTHON` pour chaque test. Il faut seulement Python, sans bibliothèque. Les deux derniers tests de chaque problème sont les plus grands.

## Rendre ton travail

Mets tes solutions dans ton dossier `IA_2026_2027/Nom_Prenom/` et suis les [consignes de dépôt](../README.md). Ne modifie pas les fichiers de ce dossier.

## Références

- ICPC, *Problem Set for The 2025 ICPC World Finals Baku* : [worldfinals.icpc.global/problems/2025/finals/index.html](https://worldfinals.icpc.global/problems/2025/finals/index.html). Les énoncés originaux appartiennent à leurs auteurs et ne sont pas copiés ici.
- iGentAI, [icpc-maestro-solutions-2025](https://github.com/iGentAI/icpc-maestro-solutions-2025) : solutions **non officielles**, utilisées pour connaître les techniques des problèmes originaux.
- Les problèmes classiques proches et les articles sont cités en bas de chaque énoncé.

Pour d'autres exercices : [Python et algorithmes 2025/2026](../../IA_2025_2026/Python/README.md).
