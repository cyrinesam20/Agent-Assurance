import unittest

from assurance_agent.rag.ingestion import charger_clauses, references_dans
from assurance_agent.rag.retriever import rechercher
from assurance_agent.tools.donnees import calculer


class TestCoeur(unittest.TestCase):
    def test_une_clause_par_passage(self):
        self.assertEqual(len(charger_clauses()), 5)

    def test_reference_exacte(self):
        self.assertEqual(references_dans("que couvre bris-glace-02 ?"), ["BRIS-GLACE-02"])
        self.assertEqual([c["ref"] for c in rechercher("BRIS-GLACE-02", "CONFORT")], ["BRIS-GLACE-02"])
        self.assertEqual(rechercher("BRIS-GLACE-99", "CONFORT"), [])

    def test_indemnite(self):
        self.assertEqual(calculer("C001", 800, "BRIS-GLACE-01")["indemnite_nette"], 700)
        self.assertEqual(calculer("C001", 50, "BRIS-GLACE-01")["indemnite_nette"], 0)
        self.assertIn("erreur", calculer("C001", 800, "DEGAT-EAUX-01"))
        self.assertIn("erreur", calculer("C001", -5, "VOL-01"))


if __name__ == "__main__":
    unittest.main()
