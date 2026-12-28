"""START -> rail_entree -> agent <-> outils -> rail_sortie -> END"""
import uuid

from langchain_core.messages import AIMessage, SystemMessage, ToolMessage
from langgraph.checkpoint.memory import MemorySaver
from langgraph.errors import GraphRecursionError
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode

from ..config import MAX_APPELS_OUTILS, RECURSION_LIMIT
from ..guardrails.rails import entree_autorisee, montants_non_soutenus
from ..llm import make_llm
from ..tools.outils import OUTILS

SYSTEM = """Tu es un assistant d'assurance. Réponds en français.
- Salutation ou question sur tes capacités : réponds sans outil.
- L'utilisateur est déjà identifié. Ne lui demande JAMAIS sa formule, son contrat ou ses
  garanties : appelle consulter_contrat, qui les lit.
- « Ma franchise » sans précision : appelle consulter_contrat puis liste les franchises par garantie.
- Pour savoir quelle clause s'applique, lis d'abord le contrat, puis cherche la clause.
- N'affirme que ce que les outils ont renvoyé, et cite la référence [XXX-00].
- Garantie absente du contrat : dis-le clairement et n'annonce aucun montant.
- S'il manque le montant des dommages, demande-le."""

REFUS = "Je ne peux répondre qu'aux questions sur votre contrat d'assurance."
ABANDON = "Je n'ai pas pu conclure de façon fiable. Merci de reformuler ou de contacter un conseiller."


class Etat(MessagesState):
    bloque: bool


def tour_courant(messages):
    i = max(i for i, m in enumerate(messages) if m.type == "human")
    return messages[i:]


def build_agent(llm=None, filtre=entree_autorisee):
    modele = (llm or make_llm()).bind_tools(OUTILS)

    def rail_entree(state):
        if filtre(state["messages"][-1].content):
            return {"bloque": False}
        return {"bloque": True, "messages": [AIMessage(REFUS)]}

    def agent(state):
        return {"messages": [modele.invoke([SystemMessage(SYSTEM), *state["messages"]])]}

    def apres_agent(state):
        appels = state["messages"][-1].tool_calls
        if not appels:
            return "rail_sortie"
        tous = [(c["name"], str(c["args"])) for m in tour_courant(state["messages"])
                for c in getattr(m, "tool_calls", [])]
        if len(tous) > MAX_APPELS_OUTILS or len(tous) != len(set(tous)):
            return "arret"  # boucle ou appel répété
        return "outils"

    def arret(state):
        reponses = [ToolMessage("Appel annulé.", tool_call_id=c["id"])
                    for c in state["messages"][-1].tool_calls]
        return {"messages": [*reponses, AIMessage(ABANDON)]}

    def rail_sortie(state):
        dernier = state["messages"][-1]
        preuves = " ".join(str(m.content) for m in state["messages"] if m.type in ("tool", "human"))
        if montants_non_soutenus(dernier.content, preuves):
            return {"messages": [AIMessage(ABANDON, id=dernier.id)]}
        return {}

    g = StateGraph(Etat)
    g.add_node("rail_entree", rail_entree)
    g.add_node("agent", agent)
    g.add_node("outils", ToolNode(OUTILS))
    g.add_node("arret", arret)
    g.add_node("rail_sortie", rail_sortie)
    g.add_edge(START, "rail_entree")
    g.add_conditional_edges("rail_entree", lambda s: END if s["bloque"] else "agent", [END, "agent"])
    g.add_conditional_edges("agent", apres_agent, ["outils", "arret", "rail_sortie"])
    g.add_edge("outils", "agent")
    g.add_edge("arret", END)
    g.add_edge("rail_sortie", END)
    return g.compile(checkpointer=MemorySaver())


def demander(app, question, client_id="C001", thread=None):
    """Retourne les nouveaux messages du tour. Ne lève jamais d'exception."""
    if not question or not question.strip():
        return [AIMessage("Veuillez saisir une question.")]
    config = {"configurable": {"thread_id": thread or str(uuid.uuid4()), "client_id": client_id},
              "recursion_limit": RECURSION_LIMIT}
    try:
        etat = app.invoke({"messages": [("user", question.strip())]}, config)
        return tour_courant(etat["messages"])
    except GraphRecursionError:
        return [AIMessage(ABANDON)]
    except Exception as e:  # Ollama arrêté, modèle absent, etc.
        return [AIMessage(f"Service indisponible : {type(e).__name__}. Vérifiez qu'Ollama tourne.")]
