import argparse, sys, uuid; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1]))
from src.agent.graph import demander

p = argparse.ArgumentParser(); p.add_argument("--contrat", required=True)
args, fil = p.parse_args(), str(uuid.uuid4())
while (q := input("Vous (vide pour quitter) : ").strip()):
    print(demander(q, fil, args.contrat)["reponse"])
