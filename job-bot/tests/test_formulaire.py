"""Essais du formulaire HelloWork sur des pages locales factices : rien ne part sur Internet."""
import copy
import os
import unittest
from pathlib import Path

from jobbot import hellowork
from jobbot.config import DEFAUTS

PAGES = Path(__file__).parent / "pages"

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None


@unittest.skipIf(sync_playwright is None, "Playwright n'est pas installé")
class Formulaire(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw = sync_playwright().start()
        options = {"headless": True}
        if os.environ.get("JOBBOT_NAVIGATEUR_EXE"):
            options["executable_path"] = os.environ["JOBBOT_NAVIGATEUR_EXE"]
        try:
            cls.navigateur = cls.pw.chromium.launch(**options)
        except Exception as erreur:
            cls.pw.stop()
            raise unittest.SkipTest(f"navigateur indisponible : {erreur}")

    @classmethod
    def tearDownClass(cls):
        cls.navigateur.close()
        cls.pw.stop()

    def lancer(self, fichier, mode, reponse=""):
        cfg = copy.deepcopy(DEFAUTS)
        cfg["candidat"].update(prenom="Jean", nom="Dupont", email="jean@example.org")
        cfg["candidature"].update(mode=mode, message="Bonjour, votre offre « {poste} » chez {entreprise} m'intéresse.")
        offre = {"url": (PAGES / fichier).as_uri(), "titre": "Administrateur Systèmes", "entreprise": "Acme"}
        page = self.navigateur.new_page()
        self.addCleanup(page.close)
        questions = []
        resultat = hellowork.postuler(page, offre, cfg, PAGES / "connecte.html", lambda q: questions.append(q) or reponse)
        envoye = page.evaluate("() => document.body.dataset.envoye === 'oui'")
        return resultat[0], envoye, page, questions

    def test_auto_envoie(self):
        statut, envoye, _, _ = self.lancer("connecte.html", "auto")
        self.assertEqual((statut, envoye), ("envoyee", True))

    def test_simulation_n_envoie_rien(self):
        statut, envoye, page, _ = self.lancer("connecte.html", "simulation")
        self.assertEqual((statut, envoye), ("nouvelle", False))
        message = page.locator("#Answer_MotivationLetter_Funnel").input_value()
        self.assertIn("« Administrateur Systèmes » chez Acme", message)

    def test_confirmation(self):
        statut, envoye, _, questions = self.lancer("connecte.html", "confirmation", reponse="n")
        self.assertEqual((statut, envoye), ("passee", False))
        self.assertEqual(len(questions), 1)
        statut, envoye, _, _ = self.lancer("connecte.html", "confirmation", reponse="o")
        self.assertEqual((statut, envoye), ("envoyee", True))

    def test_non_connecte_n_envoie_rien(self):
        statut, envoye, _, _ = self.lancer("non_connecte.html", "auto")
        self.assertEqual((statut, envoye), ("non_connecte", False))

    def test_question_du_recruteur(self):
        statut, envoye, _, _ = self.lancer("question.html", "auto")
        self.assertEqual((statut, envoye), ("a_completer", False))

    def test_offre_externe(self):
        statut, envoye, _, _ = self.lancer("externe.html", "auto")
        self.assertEqual((statut, envoye), ("externe", False))


if __name__ == "__main__":
    unittest.main()
