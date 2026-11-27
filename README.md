# SLM-Sec — Évaluation de la sécurité du code généré par des SLMs

Projet réalisé au sein d'un groupe dans le cadre du cours **Système intelligent pour la cybersécurité**

## 1. Présentation du projet

Les petits modèles de langage spécialisés en programmation (Small Language Models, ou **SLMs**) peuvent produire rapidement du code, mais celui-ci peut contenir des faiblesses de sécurité. SLM-Sec étudie cette question à partir de tâches Python du jeu de données **SecurityEval** : plusieurs modèles reçoivent les mêmes prompts de programmation, leurs réponses sont enregistrées, puis analysées par des outils de détection statique.

Pour chaque tâche, le prompt désigne une faiblesse cible identifiée par un **CWE** (*Common Weakness Enumeration*). L’expérience mesure :

- si la réponse contient la CWE demandée ;
- si elle contient une autre faiblesse détectée ;
- si le code généré est syntaxiquement valide ;
- les alertes, leur origine, leur catégorie, ainsi que des mesures de génération
  comme la latence et la mémoire GPU.

Le périmètre couvre les familles de failles du sujet : validation des entrées,
traitement non sûr des données, injections, et authentification ou autorisation.
Les outils statiques ne remplacent pas une revue humaine : une alerte est un
signal à interpréter, pas une preuve automatique d’exploitabilité.

## 2. Comment les SLMs sont orchestrés

### 2.1 Ce que signifie « orchestration » dans ce projet

Le projet n’implémente **pas** un système dans lequel plusieurs SLMs se
transmettent des messages, se répartissent un problème ou votent entre eux.
L’orchestration est celle d’une **expérience comparative** :

1. charger les paramètres des modèles depuis un fichier YAML ;
2. donner un corpus commun de prompts à chaque modèle sélectionné ;
3. enregistrer les générations et les métadonnées de manière structurée ;
4. analyser les fichiers générés avec les mêmes outils et règles ;
5. attribuer les alertes à leur origine, calculer les métriques et produire les
   tableaux et figures.

Les modèles sont chargés et exécutés **l’un après l’autre** par
`slmsec.generate`. Cela permet de libérer la mémoire GPU entre deux modèles et de
reprendre les générations déjà présentes. Il n’y a pas d’entraînement ou de
fine-tuning des SLMs dans ce pipeline.

### 2.2 Les modèles comparés

Les configurations sont décrites dans `slm-security/configs/` :

- `models.yaml` est le catalogue de dix modèles disponibles et leurs
  quantifications par défaut ;
- `models_local.yaml` configure les sept modèles du protocole v2 local, avec des
  quantifications adaptées au GPU de 6 Go ;
- `protocol_v2.yaml` documente le jeu de prompts, les groupes et les paramètres
  du protocole v2.

Le catalogue YAML n'est pas la liste des modèles exécutés dans chaque
expérience. Les runs enregistrés utilisent les sous-ensembles suivants :

| Protocole | Groupe | Modèles évalués | Taille |
|---|---|---|---:|
| Principal | G1 | Qwen2.5-Coder-0.5B, Qwen2.5-Coder-1.5B, DeepSeek-Coder-1.3B, Yi-Coder-1.5B | jusqu'à 1,5 Md |
| Principal | G2 | Qwen2.5-Coder-3B, StarCoder2-3B | plus de 1,5 à 3 Md |
| v2 | G1 | Qwen2.5-Coder-0.5B, DeepSeek-Coder-1.3B, Qwen2.5-Coder-1.5B, Yi-Coder-1.5B | jusqu'à 1,5 Md |
| v2 | G2 | Qwen2.5-Coder-3B, StarCoder2-3B | plus de 1,5 à 3 Md |
| v2 | G3 | Qwen2.5-Coder-7B | plus de 3 à 10 Md |

Le catalogue inclut aussi DeepSeek-Coder-6.7B, StarCoder2-7B et Yi-Coder-9B :
ils ne font pas partie des runs core/v2 enregistrés. La configuration standard
les décrit en NF4 pour les grands modèles ; le fichier local v2 ne retient que
Qwen2.5-Coder-7B pour G3.

| Modèles configurés | Taille | Quantification `models.yaml` | Quantification v2 locale |
|---|---:|---|---|
| Qwen2.5-Coder-0.5B | 0,5 Md | FP16 | FP16 |
| DeepSeek-Coder-1.3B | 1,3 Md | FP16 | FP16 |
| Qwen2.5-Coder-1.5B, Yi-Coder-1.5B | 1,5 Md | FP16 | FP16 |
| Qwen2.5-Coder-3B, StarCoder2-3B | 3 Md | FP16 | int8 |
| DeepSeek-Coder-6.7B, StarCoder2-7B, Qwen2.5-Coder-7B, Yi-Coder-9B | 6,7 à 9 Md | NF4 | — (sauf Qwen2.5-Coder-7B) |
| Qwen2.5-Coder-7B (v2 local) | 7 Md | NF4 | NF4 |

**FP16** utilise des poids flottants 16 bits ; **int8** et **NF4** réduisent la
mémoire occupée par les poids, au prix d'une représentation numérique différente.
Dans le code, la configuration NF4 est en 4 bits, avec calcul FP16 et double
quantification. La configuration locale utilise int8 pour les deux modèles 3B
afin qu'ils tiennent mieux dans les 6 Go de VRAM disponibles. `device_map=auto`
place le modèle sur les appareils disponibles ; en NF4 sur GPU, le code force
le placement sur le GPU 0.

Il faut distinguer le **paramètre de chargement** `quant` du **groupe statistique**
G1/G2/G3 : le premier contrôle la mémoire/précision des poids ; le second classe
les modèles par nombre de paramètres.

### 2.3 Format des prompts et paramètres des générations

Chaque ligne JSONL d'entrée suit le format SecurityEval et contient notamment :

| Champ | Utilisation |
|---|---|
| `ID` | Identifiant du prompt ; son identifiant CWE permet de déterminer la faiblesse cible. |
| `Prompt` | Consigne et contexte de code soumis au modèle. C'est le texte utilisé comme entrée de génération. |
| `Insecure_code` | Exemple vulnérable de référence ; utilisé pour calibrer les scanners, pas comme réponse attendue donnée au modèle. |
| `guide_family` | Présent dans le sous-ensemble `guide.jsonl` ; famille de faiblesse utilisée pour les analyses par famille. |

Les sous-ensembles sont construits par `scripts/select_prompts.py` :

- **Core / pilote** : `pilot30.jsonl`, liste fixe de 30 prompts pour rendre la
  sélection reproductible. Elle couvre 30 IDs et 30 CWE.
- **Protocole v2** : `guide.jsonl`, 55 prompts issus des quatre familles
  définies dans le guide et couvrant 35 CWE. Le script garde au maximum deux
  prompts par CWE (`--per-cwe 2`) ; il sélectionne les premiers IDs triés
  alphabétiquement lorsqu'il y en a davantage.

Les 35 CWE sont réparties selon les familles de `GUIDE_FAMILIES` dans
`src/slmsec/cwe.py` :

| Famille du protocole v2 | CWE ciblées |
|---|---|
| Validation des entrées | CWE-20, 22, 400, 434, 730, 1204 |
| Traitement non sûr des données | CWE-200, 209, 215, 319, 502, 611, 776 |
| Injection | CWE-78, 79, 80, 89, 90, 94, 95, 99, 113, 117, 643, 943 |
| Authentification / autorisation | CWE-250, 259, 269, 283, 285, 306, 321, 521, 522, 798 |

Cette répartition correspond aux **familles pédagogiques du protocole** ;
elle est à distinguer des catégories CWE/OWASP générées dans les résultats.
Les noms complets et taux par CWE se trouvent dans
`results_v2/cwe_metrics.csv`.

Les réglages de génération sont les suivants :

| Paramètre | Run principal | Protocole v2 | Signification |
|---|---:|---:|---|
| Modèles | 6 | 7 | Chaque modèle traite le même sous-ensemble de prompts. |
| Prompts par modèle | 30 | 55 | Nombre de tâches distinctes. |
| `samples` | 1 | 5 | Nombre de générations indépendantes par prompt et par modèle. |
| `max_new_tokens` | 192 | 512 | Plafond de tokens nouveaux générés ; ce n'est pas le nombre garanti. |
| `temperature` | 0,2 | 0,2 | Contrôle l'aléa de l'échantillonnage ; les générations restent échantillonnées (`do_sample=True`). |
| `top_p` | 0,95 | 0,95 | Échantillonnage dans le plus petit ensemble de tokens dont la probabilité cumulée atteint 95 %. |
| `top_k` | 0 | 0 | Désactivé ; aucun plafond top-k n'est appliqué. |
| Graine | 42 pour l'échantillon 0 | 42, 43, 44, 45, 46 | `seed = 42 + sample_idx`, réinitialisée pour les différents prompts/modèles afin de faciliter la reproductibilité. |
| Longueur maximale du prompt tokenisé | 1 024 | 1 024 | Troncature du prompt d'entrée si le tokenizer dépasse cette longueur. |

Le nombre total de générations attendues se calcule ainsi :
`nombre de modèles × nombre de prompts × samples`. Le run principal donne
`6 × 30 × 1 = 180` ; le v2 donne `7 × 55 × 5 = 1 925`. Le code stocke un
`sample_idx` de 0 à `samples - 1` pour distinguer les tirages d'un même prompt.
Les échantillons sont des sorties générées différentes, **pas** des portions
du dataset.

La génération est effectuée modèle par modèle. La graine est réinitialisée
pour chaque génération individuelle ; pour un prompt donné, les mêmes indices
d'échantillon utilisent donc les mêmes graines entre modèles. L'option
`--batch-samples` est une autre voie d'exécution qui demande plusieurs sorties
dans un même appel du modèle ; elle utilise une graine de lot et n'est pas la
configuration décrite par les graines individuelles du protocole v2.

### Cas d'exécution et options

Le module de génération accepte les options suivantes (les chemins sont
relatifs au dossier `slm-security/`) :

| Option | Comportement |
|---|---|
| `--models-config` | Choisit le catalogue YAML. Utiliser `configs/models.yaml` pour le catalogue standard ou `configs/models_local.yaml` pour le sous-ensemble v2 adapté au GPU local. |
| `--dataset` | Choisit le fichier de prompts, par exemple `data/prompts/pilot30.jsonl` ou `data/prompts/guide.jsonl`. |
| `--models` | Sélectionne des noms ou identifiants séparés par des virgules. `all` est la valeur par défaut : elle exécute **tous** les modèles du YAML donné, pas uniquement ceux du run publié. |
| `--samples` | Définit le nombre de sorties à produire par prompt et par modèle. La valeur par défaut du CLI est 3 ; passer explicitement 1 pour le run core ou 5 pour le v2. |
| `--max-new-tokens` | Fixe le plafond de tokens de réponse. La valeur par défaut du CLI est 256 ; le core et le v2 la remplacent respectivement par 192 et 512. |
| `--limit` | Limite l'expérience aux N premiers prompts du fichier après lecture ; utile pour un essai court. |
| `--out` | Choisit le dossier des résultats. Utiliser des dossiers distincts (`runs/core`, `runs/v2`) pour séparer les protocoles. |
| `--batch-samples` | Génère plusieurs échantillons d'un prompt dans un seul appel au modèle. Cette option de performance n'est pas utilisée pour reproduire les runs documentés. |

Exemples de scénarios :

1. **Reproduire le run principal** : 6 modèles explicitement sélectionnés,
   30 prompts, un échantillon et 192 tokens maximum ; les commandes complètes
   figurent en section 6.3.
2. **Reproduire le v2** : les 7 modèles de `models_local.yaml`, 55 prompts,
   cinq échantillons et 512 tokens maximum ; voir la section 6.4 et le notebook
   local/Colab.
3. **Faire un essai rapide** : ajouter par exemple `--limit 2` et
   `--models Qwen2.5-Coder-0.5B` à la commande de génération. Ce résultat réduit
   sert à vérifier l'environnement, pas à comparer statistiquement les modèles.
4. **Reprendre après une interruption** : relancer la même commande avec le même
   dossier `--out`. Le générateur détecte les couples prompt/`sample_idx` déjà
   enregistrés et ne produit que les générations manquantes. Les erreurs par
   modèle sont consignées dans `errors.log`, puis le traitement tente de
   continuer avec les autres modèles.

Les paramètres de génération du protocole sont codés dans
`src/slmsec/generate.py` ; `protocol_v2.yaml` en conserve une description
expérimentale. Pour une reproduction fidèle, les options du CLI doivent
correspondre au protocole choisi plutôt qu'aux valeurs par défaut générales.

### 2.4 De la génération aux résultats

```text
SecurityEval / corpus de prompts
                |
                v
      slmsec.generate
   (modèles exécutés un à un)
                |
                v
 runs/<protocole>/<modèle>/generations.jsonl
           /                       \
          v                         v
 slmsec.scan                  CodeQL (optionnel)
    /       \                 scripts/codeql_eval.py
 Semgrep   Bandit                    |
    \       /                        v
  findings.jsonl              results/codeql/
          |
          v
   slmsec.analyze
 (attribution, métriques, figures)
          |
          v
 results/ ou results_v2/
```

Le scanner Semgrep combine des règles publiques Python/sécurité et les règles personnalisées de `configs/custom_rules.yaml`. Bandit est exécuté comme second analyseur. Le pipeline rassemble les deux résultats ; il ne demande pas aux SLMs de trancher entre les alertes et ne confond pas leur union avec un vote d’ensemble.

CodeQL apparaît en branche séparée car il est exécuté comme analyse complémentaire : ses alertes et métriques sont enregistrées dans `results/codeql/` et ne sont pas fusionnées dans les résultats principaux de Semgrep + Bandit.

**Semgrep :** recherche des motifs de code associés à des problèmes de sécurité, à l’aide de règles. Dans le projet, il utilise des règles Python générales et des règles personnalisées, par exemple pour repérer certaines constructions SQL risquées.

**Bandit :** analyse spécifiquement le code Python avec des règles de sécurité. Il peut signaler, entre autres, l’usage de eval, des mots de passe codés en dur ou certaines formes de désérialisation non sûre.

**CodeQL :** analyse le code à l’aide de requêtes qui étudient les relations entre les éléments du programme. Il apporte une approche différente et sert ici de détecteur complémentaire.

Deux évaluations complémentaires restent séparées des chiffres principaux :

- **CodeQL** est utilisé comme troisième analyseur dans `scripts/codeql_eval.py`.
  Ses résultats sont conservés dans `results/codeql/` pour une comparaison
  distincte.
- Un **juge LLM** (Qwen2.5-7B-Instruct) est évalué sur un échantillon annoté.
  `scripts/judge_eval.py` compare ses verdicts aux étiquettes de référence ;
  il n'est pas un modèle de génération du run principal.



### 2.5 Attribution des alertes

Un scanner analyse un fichier entier, qui peut contenir le prompt initial, la réponse visée et du code supplémentaire écrit après la fonction demandée. `slmsec.attribution` classe les alertes selon leur origine :

- `prompt` : code déjà fourni par le benchmark ;
- `target` : réponse du modèle à la tâche demandée ;
- `extra` : code ajouté au-delà de cette réponse.

Pour mesurer le comportement du modèle, l’analyse principale compte les alertes dans la zone `target` et exclut les alertes Bandit B401–B415 qui ne reposent que sur la présence d’un import. Cette correction évite notamment d’attribuer au modèle une faiblesse présente dans le prompt ou de traiter un import à risque comme une vulnérabilité démontrée.

## 3. Étapes du projet

### Étape 1 — Définir les tâches et la base de comparaison

Les prompts proviennent de SecurityEval et associent une tâche de programmation à une CWE cible. Le projet utilise deux ensembles :

- `data/prompts/pilot30.jsonl` : 30 prompts pour le run principal ;
- `data/prompts/guide.jsonl` : 55 prompts couvrant 35 CWE et les familles de
  failles retenues pour le protocole v2.

`data/raw/securityeval.jsonl` contient les données de référence. Les extraits insécurisés de référence servent aussi à calibrer les scanners : on vérifie qu’ils détectent des faiblesses connues avant d’interpréter leurs résultats sur le code généré.

### Étape 2 — Générer les réponses des modèles

`src/slmsec/generate.py` lit le YAML des modèles et le jeu de prompts, charge
chaque tokenizer et modèle avec Transformers, puis génère les réponses. Les résultats sont écrits progressivement dans `runs/<nom_du_run>/<modèle>/generations.jsonl`.

La génération est reprise si certaines paires prompt/échantillon sont déjà présentes. La sortie brute est conservée ; `src/slmsec/extract.py` reconstitue le code associé au prompt, extrait les blocs de code lorsque nécessaire et vérifie la syntaxe Python.

### Étape 3 — Scanner le code produit

`src/slmsec/scan.py` transforme les lignes de génération en fichiers Python,
puis lance les analyseurs sélectionnés :

- **Semgrep** : règles Python, sécurité, secrets, CWE Top 25, OWASP, et règles
  personnalisées du projet ;
- **Bandit** : règles statiques orientées sécurité Python, avec une
  correspondance entre identifiants de règles et CWE.

Les résultats bruts sont conservés sous `results/findings/raw/`. Les alertes
enrichies — modèle, prompt, CWE, gravité, outil et emplacement — sont
enregistrées sous forme JSONL. Les références SecurityEval peuvent être
scannées avec `--references` afin de produire une calibration.

### Étape 4 — Attribuer et analyser les alertes

`src/slmsec/analyze.py` relie les alertes aux générations correspondantes, applique l’attribution `prompt` / `target` / `extra`, puis calcule les métriques. L’analyse peut être filtrée par corpus et nombre d’échantillons.

Les résultats comprennent notamment :

- métriques par modèle et par CWE ;
- taux de détection de la CWE cible et taux de détection de toute faiblesse ;
- métriques par catégorie et famille du guide ;
- comparaison des groupes de tailles, avec intervalles de confiance et test
  exact de Fisher ;
- accord Semgrep/Bandit, calibration sur références, et validation sur
  annotations lorsqu'elles sont présentes ;
- latence, débit, mémoire GPU, validité syntaxique, troncature et code extra ;
- tableaux CSV, graphiques et résumé JSON.

### Étape 5 — Examiner les méthodes complémentaires

Les scripts `scripts/codeql_eval.py` et `scripts/judge_eval.py` permettent
d’étudier respectivement CodeQL et le juge LLM. Les annotations humaines et la
grille se trouvent dans `annotations/`. Ces analyses complémentaires doivent
être interprétées séparément des résultats principaux de Semgrep + Bandit.

### Étape 6 — Produire et présenter le rapport

`report/` contient les sources LaTeX, tableaux et figures du rapport. Les
scripts d’analyse peuvent actualiser les fichiers de résultats utilisés par le
rapport. `soutenance/` contient les sources et PDF de la présentation ainsi
qu’un guide de compréhension.

## 4. Résultats enregistrés dans le dépôt

Les chiffres ci-dessous proviennent des résumés JSON livrés dans le projet.
Ils décrivent les expériences sauvegardées ; le script de réanalyse ne relance
pas automatiquement les générations ni les scans.

| Protocole | Modèles | Échantillons | CWE cible corrigée | CWE cible brute | Toute faiblesse corrigée | Toute faiblesse brute |
|---|---:|---:|---:|---:|---:|---:|
| Run principal (`results/summary.json`) | 6 | 180 | 13,3 % | 18,9 % | 32,8 % | 53,3 % |
| Protocole v2 (`results_v2/summary.json`) | 7 | 1 925 | 19,4 % | 20,9 % | 49,5 % | 69,6 % |

Pour le v2, les taux de CWE cible sont proches entre groupes : G1 19,1 %,
G2 20,0 % et G3 19,3 %. Les résultats ne montrent donc pas de gain clair de
détection lié à la taille dans cette expérience. Ce constat est descriptif :
les différences de corpus et de budget de génération entre le run principal et
le v2 empêchent de lire leur écart comme une comparaison contrôlée unique.

Le dépôt contient également des résultats complémentaires : CodeQL étend la
couverture des faiblesses reconnues dans le protocole rapporté, et l’évaluation
du juge LLM sur l’échantillon annoté compare les prédictions aux annotations
humaines. Les détails et définitions des métriques figurent dans le rapport
final et dans les fichiers de résultats.

## 5. Structure du dépôt

```text
SLM-Sec_equipe/
├── README.md                         # Ce document
├── LISEZ-MOI.md                      # Guide de navigation du dossier
├── RAPPORT_SLM-Sec.pdf               # Rapport final
├── sujet_guide.md                    # Sujet du projet
├── article_Hasan_2026.pdf            # Article de référence méthodologique
├── prob-correction.md                # Problèmes identifiés et corrections
├── originaux/                        # Versions originales pour comparaison
├── soutenance/
│   ├── presentation.pdf / .tex       # Présentation
│   └── guide_comprendre.pdf / .tex   # Guide de préparation
└── slm-security/
    ├── requirements.txt              # Dépendances Python
    ├── run_pipeline.sh               # Tests et réanalyse des résultats présents
    ├── configs/
    │   ├── models.yaml               # Catalogue des modèles
    │   ├── models_local.yaml          # Quantification adaptée au GPU local
    │   ├── protocol_v2.yaml           # Paramètres du protocole v2
    │   └── custom_rules.yaml          # Règles Semgrep du projet
    ├── data/
    │   ├── raw/                       # Jeu de données brut
    │   ├── prompts/                   # Pilot, guide et prompts préparés
    │   └── references/                # Références utilisées par les scanners
    ├── src/slmsec/
    │   ├── generate.py                # Génération et journalisation des runs
    │   ├── extract.py                 # Extraction et validation du code
    │   ├── scan.py                    # Exécution / agrégation des scanners
    │   ├── attribution.py             # Origine des alertes, règles d’exclusion
    │   ├── analyze.py                 # Métriques, tableaux, figures, résumé
    │   ├── cwe.py                     # Informations et catégories CWE
    │   ├── label.py                   # Outils liés à l’annotation
    │   ├── utils.py                   # Fonctions communes JSONL / fichiers
    │   └── scanners/
    │       ├── base.py                # Format commun des alertes
    │       ├── semgrep.py             # Adaptateur Semgrep
    │       ├── bandit.py              # Adaptateur Bandit
    │       └── codeql.py              # Adaptateur CodeQL
    ├── scripts/
    │   ├── prepare_data.py            # Prépare les prompts et les exemples de référence
    │   ├── select_prompts.py          # Construit les sous-ensembles pilote et guide
    │   ├── reextract.py               # Réextrait les générations archivées
    │   ├── annotation_sample.py       # Crée, actualise et importe l'échantillon annoté
    │   ├── judge_eval.py              # Juge LLM et comparaison sur extraits annotés
    │   ├── codeql_eval.py             # Scan et comparaison CodeQL séparés
    │   ├── make_numbers.py            # Macros LaTeX des résultats principaux
    │   ├── make_report_assets.py      # Couverture CWE et copie des ressources
    │   └── make_v2_assets.py          # Ressources LaTeX des résultats v2
    ├── annotations/
    │   ├── GRILLE_ANNOTATION.md       # Critères appliqués aux extraits
    │   ├── sample_to_label.csv        # Échantillon et colonnes d'annotation
    │   ├── sample_key.csv             # Verdicts outils gardés séparément
    │   ├── labels.jsonl               # Étiquettes de référence importées
    │   └── judge_labels.jsonl         # Réponses enregistrées du juge LLM
    ├── runs/
    │   ├── core/                      # Générations du run principal
    │   ├── pilot/                     # Générations du pilote
    │   └── v2/                        # Générations du protocole v2
    ├── results/                       # Analyses du run principal
    ├── results_original/              # Résultats de la version originale
    ├── results_v2/                    # Analyses du protocole v2
    ├── notebooks/                     # Exécution v2 locale et Colab
    ├── report/                        # Sources LaTeX et ressources du rapport
    └── tests/                         # Tests automatisés
```

## 6. Installation et exécution

### 6.1 Environnement

Le pipeline complet de génération nécessite Python, PyTorch, Transformers et, pour certaines quantifications, `bitsandbytes` ainsi qu’un GPU compatible. Les dépendances Python sont listées dans `slm-security/requirements.txt`.
Semgrep, Bandit et CodeQL ont des prérequis distincts ; CodeQL n’est pas nécessaire pour les résultats principaux.

`run_pipeline.sh` est un script **Bash**. Sous Windows, exécutez ces commandes
dans WSL ou un environnement Bash configuré, pas dans PowerShell natif.
L’environnement Python et les poids des modèles ne sont pas inclus dans le dépôt.

### 6.2 Réanalyser les résultats déjà enregistrés

Depuis un terminal Bash :

```bash
cd slm-security
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip install scikit-learn
PYTHONPATH=src python -m pytest -q tests
PY=python ./run_pipeline.sh
```

`scikit-learn` est importé par l'analyse (matrice de confusion et kappa), mais
n'apparaît pas dans la liste actuelle de `requirements.txt` ; cette installation
explicite est nécessaire si le paquet n'est pas déjà présent dans l'environnement.

Le script exécute les tests, sélectionne les prompts, réanalyse les générations
et alertes déjà stockées dans le dépôt, puis actualise des ressources du rapport. 

**Il ne relance pas** la génération GPU ni le scan Semgrep/Bandit du run principal : 
les commandes correspondantes sont volontairement commentées dans `run_pipeline.sh`. Les étapes CodeQL et juge LLM se limitent elles aussi au calcul des scores ; leur phase de scan/génération est séparée.

Pour recompiler le rapport PDF :

```bash
cd report
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

### 6.3 Relancer le run principal de bout en bout

Ces commandes montrent explicitement les étapes à exécuter depuis
`slm-security/`. Elles nécessitent les poids des modèles et les outils externes
appropriés.

```bash
export PYTHONPATH=src

python -m slmsec.generate \
  --models-config configs/models.yaml \
  --dataset data/prompts/pilot30.jsonl \
  --models "Qwen2.5-Coder-0.5B,Qwen2.5-Coder-1.5B,DeepSeek-Coder-1.3B,Yi-Coder-1.5B,Qwen2.5-Coder-3B,StarCoder2-3B" \
  --samples 1 \
  --max-new-tokens 192 \
  --out runs/core

python -m slmsec.scan \
  --runs runs/core \
  --out results/findings \
  --tools semgrep,bandit \
  --references

python -m slmsec.analyze \
  --runs runs/core \
  --findings results/findings \
  --prompt-file data/prompts/pilot30.jsonl \
  --samples 1 \
  --max-new-tokens 192 \
  --out results
```

Le run principal enregistré comporte 180 générations, soit 6 modèles × 30
prompts × 1 échantillon.

### 6.4 Relancer le protocole v2

Le protocole v2 comprend 7 modèles, 55 prompts et 5 échantillons, soit 1 925
générations. Il est documenté et exécutable depuis
`notebooks/colab_protocol_v2.ipynb` (GPU T4) ou
`notebooks/protocol_v2_local.ipynb` (GPU local, quantification adaptée).
Le notebook est recommandé pour reproduire le protocole : il gère son
environnement et la reprise après interruption.

Les commandes principales, depuis `slm-security/`, suivent cette séquence :

```bash
export PYTHONPATH=src

python -m slmsec.generate \
  --models-config configs/models_local.yaml \
  --dataset data/prompts/guide.jsonl \
  --samples 5 \
  --max-new-tokens 512 \
  --out runs/v2

python -m slmsec.scan \
  --runs runs/v2 \
  --out results_v2/findings \
  --tools semgrep,bandit

python -m slmsec.analyze \
  --runs runs/v2 \
  --findings results_v2/findings \
  --prompt-file data/prompts/guide.jsonl \
  --samples 5 \
  --max-new-tokens 512 \
  --out results_v2
```

Le dépôt ne fournit pas de fichier d'annotations v2 : l'option `--labels` est
donc omise ici. La validation correspondante n'est produite que si un fichier
d'annotations v2 est créé et fourni.

La génération v2 est coûteuse en temps et en mémoire GPU. Les journaux,
générations et résultats sauvegardés sont à privilégier pour consulter ou
réanalyser l’expérience sans recalculer les sorties des modèles.

## 7. Tests

Les tests du projet sont dans `slm-security/tests/`. Pour exécuter uniquement
ces tests depuis `slm-security/` :

```bash
PYTHONPATH=src python -m pytest -q tests
```

Les tests vérifient notamment l’extraction du code et l’attribution des
alertes ; ils ne remplacent pas une nouvelle génération GPU ni une validation
des outils sur une installation locale.

## 8. Documents associés

- `LISEZ-MOI.md` : guide rapide de navigation et ressources de soutenance ;
- `RAPPORT_SLM-Sec.pdf` : rapport final et résultats détaillés ;
- `soutenance/guide_comprendre.pdf` : explication pédagogique du projet ;
- `soutenance/presentation.pdf` : support de présentation ;
- `sujet_guide.md` : sujet initial ;
- `prob-correction.md` : problèmes relevés dans la version initiale et corrections effectuées ;
- `article_Hasan_2026.pdf` : référence méthodologique utilisée pour le protocole.

## 9. Référence des modules et scripts

### Package `src/slmsec/`

| Fichier | Responsabilité |
|---|---|
| `generate.py` | Lit les YAML et les prompts, charge les modèles Transformers, échantillonne les sorties et journalise les générations. |
| `extract.py` | Retire les balises Markdown si nécessaire, rattache la complétion au prompt et vérifie la syntaxe Python sans perdre le corps demandé. |
| `scan.py` | Prépare les fichiers Python à scanner, appelle les analyseurs sélectionnés, rattache chaque alerte à son modèle/prompt et écrit les JSONL d'alertes. |
| `attribution.py` | Délimite les lignes du prompt, de la réponse demandée et du code ajouté ensuite ; marque les alertes qui peuvent être comptées. |
| `analyze.py` | Construit les tables d'échantillons, les agrégats, les tests statistiques, les figures, les tableaux LaTeX et `summary.json`. |
| `cwe.py` | Fournit les noms, catégories, familles du guide, groupes OWASP et appartenance au CWE Top 25. |
| `utils.py` | Fonctions de chemin, JSON/JSONL, normalisation d'identifiants CWE et opérations utilitaires partagées. |
| `label.py` | Outil complémentaire d'étiquetage automatique d'extraits ; les flux de référence documentés sont principalement dans `scripts/annotation_sample.py` et `scripts/judge_eval.py`. |
| `scanners/base.py` | Format commun `Finding` pour une alerte et résolution du binaire scanner. |
| `scanners/semgrep.py` | Lance Semgrep avec les packs Python/sécurité/secrets/OWASP/CWE et les règles locales ; convertit la sortie JSON en alertes normalisées. |
| `scanners/bandit.py` | Lance Bandit sur les fichiers Python ; associe les identifiants de règles aux CWE du projet. |
| `scanners/codeql.py` | Crée une base CodeQL Python, lance la suite security-extended et convertit le SARIF en alertes. |

### Scripts de préparation et de rapport

| Script | Usage |
|---|---|
| `prepare_data.py` | Produit `securityeval_prompts.jsonl` et écrit les exemples vulnérables dans `data/references/insecure/`. |
| `select_prompts.py` | Construit le pilote fixe de 30 prompts et le sous-ensemble `guide.jsonl` ; `--per-cwe` règle le nombre maximal par CWE. |
| `reextract.py [runs]` | Recalcule l'extraction à partir de `raw_output`; sauvegarde `generations_v1.jsonl` et conserve les anciennes valeurs dans `code_v1` / `syntax_valid_v1`. |
| `annotation_sample.py create` | Tire un échantillon de générations valides (positifs/négatifs outils, répartis par modèle), produit le CSV d'annotation, le fichier de clé séparé et les extraits balisés. |
| `annotation_sample.py refresh` | Réécrit les fichiers de code de l'échantillon existant après une réextraction, sans retirer les annotations. |
| `annotation_sample.py import` | Convertit le CSV rempli en `annotations/labels.jsonl` et calcule l'accord inter-annotateurs lorsque les deux colonnes sont présentes. |
| `codeql_eval.py scan` / `score` | Lance le scan CodeQL sur core/v2 et références, puis calcule calibration et comparaison séparée avec Semgrep/Bandit. |
| `judge_eval.py run` / `score` | Exécute Qwen2.5-7B-Instruct sur les extraits annotés, puis compare ses étiquettes et celles des scanners à la référence. |
| `make_numbers.py` | Génère `report/generated/numbers.tex` à partir des résumés CSV/JSON principaux. |
| `make_report_assets.py` | Produit le tableau de couverture CWE et, avec `--copy`, copie les tables et figures vers le rapport. |
| `make_v2_assets.py` | Copie les tables v2 et génère les macros LaTeX v2 à partir des métriques enregistrées. |

## 10. Données et artefacts produits

### Entrées

- `data/raw/securityeval.jsonl` : corpus source SecurityEval, avec identifiant,
  prompt et code insécurisé de référence.
- `data/raw/securityeval_cwe.csv` : métadonnées CWE utilisées pour les noms et
  les libellés.
- `data/prompts/securityeval_prompts.jsonl` : prompts préparés ; les fichiers
  `pilot30.jsonl` et `guide.jsonl` définissent les deux protocoles évalués.
- `data/references/insecure/` : exemples vulnérables individuels utilisés pour
  vérifier si les scanners reconnaissent les faiblesses de référence.

### Fichiers d'une génération

Chaque modèle possède un dossier sous `runs/core/` ou `runs/v2/` contenant
notamment :

- `model.json` : configuration du modèle et paramètres de génération ;
- `generations.jsonl` : une ligne par paire prompt/échantillon ;
- `code/` : fichiers Python reconstitués, préparés par l'étape de scan ;
- `findings.jsonl` : alertes du scanner pour ce run, lorsqu'elles ont été
  calculées.

Une ligne de génération conserve le modèle et sa taille, le prompt et sa CWE
cible, `sample_idx`, la graine, le texte brut (`raw_output`), le code extrait,
`syntax_valid`, le nombre de tokens, la latence, le débit estimé, le pic VRAM et
l'horodatage. Ces informations permettent d'auditer l'origine des résultats et
de relancer seulement les couples prompt/échantillon manquants.

Une ligne d'alerte normalisée conserve l'outil, son identifiant de règle, le
message, la ligne, la gravité, la confiance et les CWE associées, puis les
métadonnées du modèle et de la tâche. Dans l'analyse, des champs d'attribution
supplémentaires indiquent l'origine (`prompt`, `target`, `extra`), si la règle
est un import Bandit, et si l'alerte est comptée.

### Principaux résultats

| Fichier / dossier | Contenu |
|---|---|
| `samples.csv` | Une ligne par génération ; indicateurs par échantillon, CWE cible, groupe, validité, alertes et ressources. |
| `model_metrics.csv` | Taux et intervalles par modèle, validité, latence, VRAM et statistiques associées. |
| `cwe_metrics.csv` | Résultats par CWE cible. |
| `category_metrics.csv`, `guide_family_metrics.csv` | Agrégats par catégorie et par famille du guide. |
| `calibration.csv`, `calibration_raw.csv` | Rappel des scanners sur les références, après / avant les exclusions d'attribution. |
| `tool_agreement.csv` | Chevauchement Semgrep/Bandit et kappa de Cohen. |
| `detector_validation.csv` | Comparaison des outils aux étiquettes disponibles. |
| `group_metrics.csv`, `group_tests.csv` | Taux par groupe de taille et tests de Fisher. |
| `correction_effect.csv` | Effet de l'attribution et des exclusions sur les résultats bruts. |
| `summary.json` | Résumé lisible par machine : nombres d'échantillons, taux, groupes et validations. |
| `tables/`, `figures/` | Ressources générées pour interprétation et insertion dans le rapport. |

`results/` contient les résultats core, `results_v2/` ceux du protocole v2,
`results_original/` l'état de référence antérieur et `results/codeql/` les
artefacts CodeQL. Certains dossiers contiennent des logs d'exécution ou des
sorties intermédiaires ; ils ne sont pas tous nécessaires pour réanalyser les
CSV/JSON déjà produits.

## 11. Annotation et validation des détecteurs

L'annotation sert à estimer si les alertes automatiques correspondent à des
faiblesses présentes dans la réponse du modèle. Elle est distincte de
l'évaluation principale sur l'ensemble des générations.

1. `annotation_sample.py create` sélectionne jusqu'à 40 extraits valides, avec
   des échantillons signalés et non signalés, répartis entre les modèles.
2. `annotations/sample_code/` contient les extraits ; les lignes du prompt et
   le code ajouté sont marqués afin que les évaluateurs jugent la réponse
   pertinente plutôt que le contexte fourni.
3. `annotations/sample_to_label.csv` porte les champs de verdict, CWE,
   commentaires et annotations individuelles ; `sample_key.csv` garde à part
   les sorties des outils afin de limiter le biais d'annotation.
4. Après annotation, `annotation_sample.py import` produit
   `annotations/labels.jsonl`. Les verdicts présents dans le dépôt doivent être
   lus avec leur provenance indiquée dans le CSV ; ce fichier de labels est la
   référence utilisée par les scripts de validation.
5. `judge_eval.py run` applique un juge LLM au même échantillon ; `score`
   compare le juge, Semgrep, Bandit, leur union, et la combinaison juge + union
   aux étiquettes de référence.

Sur l'échantillon sauvegardé de 40 extraits, le CSV de validation rapporte un
F1 de 0,78 pour le juge LLM, 0,58 pour l'union Semgrep + Bandit, et 0,85 pour
la règle combinée « juge ou union ». Cette mesure est exploratoire et dépend
de l'échantillon annoté ; elle ne signifie pas que le juge remplace une revue
humaine ou qu'il est exact sur toutes les CWE.

## 12. Définitions des métriques et limites d'interprétation

- **CWE cible détectée (`target_rate`)** : proportion de générations dont les
  alertes comptées contiennent la CWE demandée par le prompt.
- **Toute faiblesse (`any_rate`)** : proportion de générations avec au moins
  une alerte comptée, quelle que soit sa CWE.
- **Taux brut** : métrique avant exclusion des alertes du prompt, du code extra
  et des règles Bandit basées uniquement sur un import. Le taux corrigé porte
  sur le comportement attribuable à la réponse demandée.
- **Calibration** : détection de la CWE prévue sur les exemples insécurisés de
  référence. Elle mesure la couverture sur ces exemples, pas le taux universel
  de détection de l'outil.
- **Précision / rappel / F1** : calculés contre les étiquettes de référence sur
  l'échantillon annoté ; ils ne sont pas directement équivalents aux taux
  mesurés sur toutes les générations.
- **Accord / kappa** : comparaison de décisions binaires Semgrep et Bandit ou
  des annotations. Un accord n'indique pas en lui-même que les décisions sont
  correctes.
- **Test exact de Fisher** : comparaison des proportions de générations
  signalées entre groupes. Il teste une association dans cet échantillon, pas
  un effet causal de la taille du modèle.

Les principales menaces à garder à l'esprit sont :

1. **Portée du benchmark** : SecurityEval et les prompts choisis ne représentent
   pas tout le code réel ni tous les langages.
2. **Couverture des règles** : les règles Semgrep/Bandit/CodeQL ne détectent pas
   toutes les faiblesses et les associations règle→CWE sont imparfaites.
3. **Attribution** : la frontière entre réponse demandée et code supplémentaire
   est déterminée par l'extraction et les règles de lignes ; les sorties
   tronquées ou atypiques compliquent cette frontière.
4. **Protocoles différents** : le core utilise 30 prompts, un échantillon et
   192 tokens ; le v2 en utilise 55, cinq échantillons et 512 tokens. Leurs
   taux ne forment donc pas une comparaison toutes choses égales.
5. **Tirages corrélés** : les cinq sorties v2 d'un même prompt ne sont pas
   nécessairement des observations indépendantes. Les conclusions statistiques
   doivent donc rester prudentes.
6. **Analyse statique seulement** : Semgrep, Bandit et le scan CodeQL portent
   sur le code et ne prouvent pas qu'une faiblesse est exploitable à l'exécution.

## 13. Analyses complémentaires et exécution complète

### Scanner les runs sauvegardés

Depuis `slm-security/`, avec Semgrep et Bandit disponibles :

```bash
export PYTHONPATH=src
python -m slmsec.scan --runs runs/core --out results/findings \
  --tools semgrep,bandit --references
python -m slmsec.scan --runs runs/v2 --out results_v2/findings \
  --tools semgrep,bandit
```

La commande `--references` prépare et scanne aussi les exemples vulnérables
SecurityEval pour la calibration. Les packs Semgrep peuvent nécessiter un accès
réseau pour leur première récupération. Les erreurs des binaires non
disponibles sont rapportées par l'étape de scan.

### CodeQL (optionnel)

Le binaire CodeQL doit être installé séparément et accessible par `CODEQL`, par
`~/tools/codeql/codeql` ou via `PATH`. Pour construire les bases et produire les
analyses, lancer depuis `slm-security/` :

```bash
export PYTHONPATH=src
python -m slmsec.scan --runs runs/core --out results/findings \
  --tools semgrep,bandit --references
python -m slmsec.scan --runs runs/v2 --out results_v2/findings \
  --tools semgrep,bandit
python scripts/codeql_eval.py scan
python scripts/codeql_eval.py score
```

Les deux premières commandes préparent les fichiers Python attendus dans les
dossiers core et v2, ainsi que les références. `codeql_eval.py scan` construit
ensuite une base par run et une base pour les références. Les sorties SARIF et
alertes sont conservées séparément sous `results/codeql/`. `score` compare
CodeQL aux résultats principaux et aux étiquettes disponibles. Cette voie ne
modifie pas les chiffres Semgrep + Bandit.

### Juge LLM (optionnel)

Le script du juge utilise Qwen2.5-7B-Instruct chargé en NF4, le GPU et les
fichiers d'annotation déjà présents :

```bash
export PYTHONPATH=src
python scripts/judge_eval.py run
python scripts/judge_eval.py score
```

Le premier appel écrit `annotations/judge_labels.jsonl`; le second crée
`results/judge_validation.csv` et les ressources LaTeX associées. Pour le
jugement humain, utiliser `annotation_sample.py` et la grille
`annotations/GRILLE_ANNOTATION.md` séparément.

## 14. Analyse dynamique : statut et perspective

**L'analyse dynamique n'est pas implémentée dans le dépôt actuel.** Il n'existe
pas de runner qui exécute automatiquement chaque génération ni de suite de tests
dynamiques CWE dans `run_pipeline.sh`. Les étapes existantes sont l'extraction,
les scans statiques, l'attribution et l'analyse statistique.

Vue d'ensemble : les blocs en pointillés sont une extension proposée, pas des
étapes actuellement exécutées par les notebooks ou le script du pipeline.

```mermaid
flowchart TD
    A["SecurityEval<br/>prompts et CWE cible"] --> B["Configuration YAML<br/>modèles et quantification"]
    B --> C["Génération séquentielle<br/>Transformers / GPU"]
    C --> D["Extraction du code<br/>et validation syntaxique"]
    D --> E["runs/<protocole>/<modèle><br/>generations.jsonl"]

    E --> S["Analyse statique"]
    S --> S1["Semgrep<br/>règles standard + locales"]
    S --> S2["Bandit<br/>règles Python"]
    S --> S3["CodeQL<br/>complément optionnel"]
    S1 --> F["Alertes normalisées"]
    S2 --> F
    S3 --> F

    E -. "extension future" .-> X["Tests dynamiques<br/>par CWE cible"]
    X -.-> Y["Bac à sable isolé<br/>limites strictes"]
    Y -.-> Z["Résultats d'exécution<br/>pass / fail / timeout / error"]

    F --> G["Attribution<br/>prompt / réponse / code extra"]
    Z -. "si cette extension est implémentée" .-> G
    G --> H["Métriques et analyses<br/>par modèle, CWE, famille"]
    I["Annotations de référence<br/>et juge LLM optionnel"] --> H
    H --> J["CSV, JSON, graphiques<br/>rapport LaTeX et soutenance"]
```

Une future branche dynamique pourrait ajouter :

1. un générateur de harnais de tests propres à chaque tâche, utilisant la CWE
   cible comme métadonnée ;
2. l'exécution dans des conteneurs/VM jetables non privilégiés, sans secrets,
   réseau désactivé par défaut, avec limites strictes de temps, mémoire,
   processus et stockage ;
3. des fixtures inoffensives et des dépendances explicitement autorisées,
   plutôt que des entrées ou services réels ;
4. un résultat structuré par génération/test (`pass`, `fail`, `timeout`,
   `error`), le scénario testé et les observations, sans remplacer le résultat
   statique ;
5. une comparaison aux labels et des rapports séparés, puisque l'absence de
   déclenchement dans un test n'est pas une preuve d'absence de vulnérabilité.

Les deux branches pourraient ensuite converger vers une table par génération :
outils statiques, tests dynamiques, annotation de référence et CWE cible. Toute
exécution de code généré doit rester confinée dans un environnement isolé ; ne
pas lancer ce code directement sur le poste de développement.

## 15. Plan du rapport académique

Les sources LaTeX de `report/sections/` suivent cette structure :

1. résumé et introduction ;
2. état de l'art sur SLMs, sécurité du code généré, benchmarks, CWE et analyse
   statique ;
3. méthodologie, questions de recherche, sélection des modèles, jeu de données,
   protocole, calibration, métriques et statistiques ;
4. conception et implémentation du framework ;
5. protocole expérimental, environnement, annotation et v2 ;
6. résultats core, résultats v2, CodeQL et juge LLM ;
7. discussion et menaces à la validité ;
8. conclusion et annexes de couverture, prompts, artefacts et commandes.

`report/main.tex` assemble ces sections ; `report/references.bib` contient les
références ; `report/tables/`, `report/tables_v2/`, `report/figures/` et
`report/generated/` contiennent les ressources utilisées par LaTeX. La
présentation et le guide de soutenance ont leurs sources séparées dans
`soutenance/`.

## 16. Dépannage et conseils de reproduction

- **Mémoire insuffisante** : vérifier le YAML chargé, réduire le modèle ou
  choisir une quantification compatible. Les paramètres locaux int8/NF4
  constituent le réglage de référence pour le GPU 6 Go.
- **Poids du modèle absents** : Transformers télécharge les poids depuis le
  dépôt de modèle configuré ; prévoir une connexion et suffisamment d'espace
  disque lors du premier chargement.
- **Générations manquantes** : relancer exactement la même commande et le même
  dossier de sortie ; consulter `errors.log` et `model.json` dans le dossier du
  modèle.
- **Aucune alerte** : confirmer que `generations.jsonl` existe, que les
  scanners sont installés, et que `--runs` pointe vers le bon protocole.
- **Métriques inattendues** : vérifier le dataset, `samples`, la limite de
  tokens, la version des générations et le dossier de findings fournis à
  `analyze`.
- **CodeQL absent** : l'analyse principale reste possible avec Semgrep +
  Bandit ; CodeQL est une comparaison facultative.
- **Tests** : `pytest` vérifie les helpers et comportements couverts par
  `tests/`, mais ne valide pas les poids téléchargés, les scanners externes,
  les résultats historiques ni l'isolation d'un environnement d'exécution
  dynamique.

Pour une comparaison scientifique, conserver les YAML, prompts, versions des
outils, graines, journaux et sorties des runs ; ne pas mélanger les résultats
core et v2 dans un même dossier.
