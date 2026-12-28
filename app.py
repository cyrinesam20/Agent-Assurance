"""Démo en ligne de commande : python app.py C001"""
import sys
import uuid

from assurance_agent.agent.graph import build_agent, demander

client = sys.argv[1] if len(sys.argv) > 1 else "C001"
app, fil = build_agent(), str(uuid.uuid4())
while (q := input("\nVous (quit pour sortir) > ")) != "quit":
    messages = demander(app, q, client, fil)
    for m in messages:
        for appel in getattr(m, "tool_calls", []):
            print("  [outil]", appel["name"], appel["args"])
    print("Agent :", messages[-1].content)
