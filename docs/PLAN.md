# Plan de travail et répartition

## Qui fait quoi
| Domaine | Responsable | Relecture |
|---|---|---|
| Corpus, découpage, moteur du livrable 1, référence exacte (`rag/`) | Cyrine | Syrine |
| Outil `rechercher_clauses` | Cyrine | Syrine |
| Grille de choix du modèle | Cyrine | Syrine |
| Contrats, `consulter_contrat`, `calculer_indemnite` (`tools/`) | Syrine | Cyrine |
| Rails d'entrée et de sortie (`guardrails/`) | Syrine | Cyrine |
| Graphe, arrêt, erreurs, mémoire (`agent/`) | Syrine | Cyrine |
| Script d'évaluation et marges (`eval/`) | Cyrine | Syrine |
| Jeu de test, annotation manuelle, présentation, démo | les deux | croisée |

Chacune doit savoir expliquer tout le code à la soutenance.

## Étapes
Chaque étape se termine quand son critère « fini » est vrai.

### 0. Mise en place (ensemble)
- [ ] Créer le dépôt privé, ajouter la binôme, installer, lancer les tests.
- [ ] Demander au prof : corpus fourni ou à rédiger ? date de rendu ? machine de la démo ?
- [ ] Figer les interfaces : noms et arguments des outils, format de `testset.jsonl`.
Fini : tests verts et `python app.py` répond sur les deux machines.

### 1. Données (C : clauses, S : contrats)
- [ ] 25 à 40 clauses, dont des références voisines (-01, -02) pour piéger la recherche.
- [ ] 5 à 8 clients, avec des formules différentes.
- [ ] Vérifier ensemble que chaque référence d'un contrat existe dans les documents.
Fini : chacune a relu les données de l'autre.

### 2. Recherche documentaire (C)
- [ ] Brancher les composants du livrable 1 dans `rag/retriever.py`, réindexés sur ce corpus.
- [ ] 15 questions avec la clause attendue ; mesurer le rang avant et après reclassement.
- [ ] Vérifier que les formulations « BRIS GLACE 02 » ou « bris-glace-2 » sont gérées.
- [ ] Traiter une garantie présente au corpus mais hors formule (le filtre actuel la masque).
Fini : les mesures sont notées dans CONCEPTION.md.

### 3. Outils et calcul (S)
- [ ] Valider les arguments, messages d'erreur exploitables, tests de cas limites.
- [ ] Ajouter les autres paramètres de calcul du corpus (vétusté, taux) s'il y en a.
Fini : tests verts.

### 4. Agent (S, avec C pour les descriptions d'outils)
- [ ] Essayer les 7 formes à la main et lire les appels d'outils.
- [ ] Ajuster descriptions et prompt ; noter chaque changement et son effet.
- [ ] Tester entrée vide, client inconnu, Ollama arrêté, boucle.
- [ ] Tester une question de suivi (« et la lunette arrière ? »).
Fini : aucune exception, l'agent s'arrête toujours.

### 5. Garde-fous (S)
- [ ] Rail d'entrée : compter les faux refus et les hors-sujet acceptés (salutations, suivis, références).
- [ ] Rail de sortie : il contrôle seulement les montants suivis de DT/TND/dinars. L'étendre
      aux références citées et à « couvert » pour une garantie non souscrite ; envisager
      `self check output` de NeMo et comparer avec/sans.
Fini : résultats notés.

### 6. Choix du modèle (C)
- [ ] Éliminer dans l'ordre : appels d'outils fiables, entrées, mémoire disponible.
- [ ] Comparer seulement les survivants, sur le même jeu.
Fini : grille remplie.

### 7. Évaluation (les deux)
- [ ] Jeu d'environ 70 requêtes (~10 par forme, C en rédige la moitié, S l'autre), avec
      proportions réalistes et justifiées, au moins 2 sans réponse, 1 hors périmètre, 1 référence.
- [ ] Chacune teste surtout la partie codée par l'autre.
- [ ] Annoter à la main, chacune de son côté, les 30 mêmes réponses ; comparer au juge
      (accord en %, désaccords analysés). Juge peu fiable : compter à la main.
- [ ] Figer l'agent, puis relancer toute l'évaluation.
- [ ] Ne rien conclure d'un écart inférieur à deux fois la marge.
Fini : tableau par forme avec marges et diagnostic des échecs.

### 8. Présentation et démo (les deux)
- [ ] Les 5 points : jeu annoté, outils et recherche, choix du modèle, mesures, agent vs chaîne.
- [ ] Démo : les 7 exemples du sujet ; vidéo de secours.
- [ ] Répéter en se posant des questions sur la partie de l'autre.

## Méthode Git
Une branche par tâche (`feat/rag-reference`, `feat/outil-calcul`), une Pull Request relue par
l'autre, `main` toujours exécutable.
```bash
git switch main && git pull
git switch -c feat/ma-tache
git add . && git commit -m "Ajoute ..."
git push -u origin feat/ma-tache      # puis ouvrir la Pull Request sur GitHub
```
