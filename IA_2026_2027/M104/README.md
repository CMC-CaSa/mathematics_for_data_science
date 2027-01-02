# M104 : Appliquer les mathématiques pour le traitement des données

[← Année 2026/2027](../README.md)

Cours et travaux pratiques du module M104, filière Intelligence artificielle. Formateur : Mr. KELLA OMAR.

## Contenu

| Dossier | Ce que tu y trouves |
|---|---|
| [`Cours/`](Cours/) | Le cours : [`M104_version_3.pptx`](Cours/M104_version_3.pptx), 396 diapos |
| [`Manuel/`](Manuel/) | Le manuel de TP : [`Manuel_TP_M104_version_2_Stagiaires.pdf`](Manuel/Manuel_TP_M104_version_2_Stagiaires.pdf), 106 pages : activités et énoncés |
| [`TP/`](TP/) | Les 9 notebooks à compléter, leurs données et le [fascicule Word](TP/Fascicule_TP_M104_etudiants.docx) |
| [`Corriges/`](Corriges/) | Les 9 notebooks corrigés et le [manuel complet avec corrections](Corriges/Manuel_TP_M104_version_2.pdf), 188 pages |

**Numéros de diapos :** ceux des notebooks correspondent au cours version 3, celui de ce dossier. Ceux du manuel PDF correspondent à la version 4 : cherche alors la notion par le titre du chapitre.

## Les 9 TP

| TP | Domaine | Notion | Données | Corrigé |
|---|---|---|---|---|
| [TP 1](TP/TP1_algebre_engrais.ipynb) | Industrie chimique | Systèmes linéaires, matrices | Dans l'énoncé | [Corrigé](Corriges/TP1_algebre_engrais_corrige.ipynb) |
| [TP 2](TP/TP2_education_statistiques_descriptives.ipynb) | Éducation | Statistiques descriptives | `eleves_maths.csv` | [Corrigé](Corriges/TP2_education_statistiques_descriptives_corrige.ipynb) |
| [TP 3](TP/TP3_medecine_bayes.ipynb) | Médecine | Probabilités, Bayes | `tumeurs_sein.csv` | [Corrigé](Corriges/TP3_medecine_bayes_corrige.ipynb) |
| [TP 4](TP/TP4_industrie_controle_qualite.ipynb) | Industrie | Contrôle qualité, lois et tests | `segments_piston.csv`, `boites_jus.csv` | [Corrigé](Corriges/TP4_industrie_controle_qualite_corrige.ipynb) |
| [TP 5](TP/TP5_physique_poisson.ipynb) | Physique | Loi de Poisson | Dans l'énoncé | [Corrigé](Corriges/TP5_physique_poisson_corrige.ipynb) |
| [TP 6](TP/TP6_education_tests_t.ipynb) | Éducation | Tests t | `eleves_maths.csv` | [Corrigé](Corriges/TP6_education_tests_t_corrige.ipynb) |
| [TP 7](TP/TP7_biologie_anova.ipynb) | Biologie | ANOVA | `manchots.csv` | [Corrigé](Corriges/TP7_biologie_anova_corrige.ipynb) |
| [TP 8](TP/TP8_industrie_regression_multiple.ipynb) | Automobile | Régression multiple | `voitures.csv` | [Corrigé](Corriges/TP8_industrie_regression_multiple_corrige.ipynb) |
| [TP 9](TP/TP9_genetique_education_khi_carre.ipynb) | Génétique, éducation | Khi-carré | `eleves_maths.csv` | [Corrigé](Corriges/TP9_genetique_education_khi_carre_corrige.ipynb) |

**Cherche d'abord seul, puis ouvre le corrigé** pour comparer ta méthode et ton interprétation.

Les TP 4 et 5 utilisent des tests de la partie 3 du cours : fais-les après cette partie.

## Lancer un TP

1. Télécharge le dépôt (bouton **Code**, puis **Download ZIP**) ou mets ton fork à jour.
2. Installe les bibliothèques : `pip install numpy pandas matplotlib scipy scikit-learn jupyter`
3. Ouvre le notebook depuis le dossier `TP/`. Le dossier `donnees/` doit rester à côté.
4. Exécute la première cellule, puis complète les cellules `# À compléter`.

**Avec Google Colab :** dans les fichiers de la session, crée un dossier `donnees` et dépose dedans les fichiers CSV du TP.

## Rendre ton travail

Copie le notebook dans ton dossier `IA_2026_2027/Nom_Prenom/` et suis les [consignes de dépôt](../README.md). Ne modifie pas les fichiers de ce dossier.

## Droits

Le manuel est adapté du manuel de l'OFPPT. Ce n'est pas une édition officielle. Ce dépôt n'accorde aucune licence sur ces supports : voir le [README principal](../../README.md). Sources des données : [`DATASETS.md`](../../DATASETS.md).
