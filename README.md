# Agent documentaire métier : assurance « Suis-je couvert ? »

Projet NLP, 3e année cycle ingénieur. Binôme : **Cyrine Sammouda** et **Syrine Trabelsi**.

## Objectif
Un agent conversationnel qui répond à un assuré à partir des conditions du contrat, des données
structurées et de calculs, et dont on mesure la fiabilité.

## Architecture
```mermaid
flowchart LR
  U[Utilisateur] --> E[Rail d'entrée]
  E -->|hors périmètre| R[Refus]
  E --> A[Agent LangGraph]
  A <--> T[consulter_contrat / rechercher_clauses / calculer_indemnite]
  A --> S[Rail de sortie] --> Rep[Réponse]
```

| Outil | Rôle | Source |
|---|---|---|
| `consulter_contrat` | formule, franchises, plafonds | `data/structured/contrats.json` |
| `rechercher_clauses` | clauses, exclusions, référence exacte | `data/documents/` (FAISS + cross-encoder) |
| `calculer_indemnite` | montant net | calcul Python |

## Installation
Prérequis : Python 3.10+, [Ollama](https://ollama.com).
```bash
python -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
ollama pull nemotron-3-nano:4b
```

## Utilisation
```bash
python -m unittest discover tests   # tests sans modèle
python app.py C001                  # démo
python eval/run_eval.py             # évaluation
```

## Structure
```
data/            documents (clauses) et contrats : données fictives
src/assurance_agent/
  rag/           découpage, recherche, reclassement
  tools/         les 3 outils et la logique métier
  agent/         graphe LangGraph
  guardrails/    rails d'entrée et de sortie
eval/            jeu de test, métriques, évaluation
tests/           tests unitaires
docs/            plan et répartition, note de conception
```

## État
Squelette de départ. Voir [docs/PLAN.md](docs/PLAN.md). Aucune mesure n'est encore disponible.
