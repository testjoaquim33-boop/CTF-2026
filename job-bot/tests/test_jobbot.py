import copy
import unittest

from jobbot import hellowork
from jobbot.config import DEFAUTS
from jobbot.modeles import Offre
from jobbot.score import evaluer
from jobbot.texte import analyser_salaire, annees_experience_demandees, contient_mots, contient_un_synonyme, normaliser

PAGE = """
<ul><li data-id-storage-target="item" data-id-storage-item-id="111">
 <form><input type="hidden" name="offerId" value="111"><input type="hidden" name="title" value="Administrateur Syst&#xE8;mes et R&#xE9;seaux H/F">
 <input type="hidden" name="company" value="Acme"></form>
 <a data-cy="offerTitle" href="/fr-fr/emplois/111.html" title="Administrateur Syst&#xE8;mes et R&#xE9;seaux H/F - Acme"><h3><span>Administrateur</span></h3></a>
 <div data-cy="localisationCard"> Paris - 75 </div><div data-cy="contractCard"> CDI </div>
 <div class="tag">45&#x202F;000 - 60&#x202F;000 &#x20AC; / an</div><div>il y a 11 heures</div></li>
<li data-id-storage-item-id="222"><input type="hidden" name="title" value="Technicien support H/F">
 <input type="hidden" name="company" value="Beta"><div data-cy="localisationCard">Nanterre - 92</div><div data-cy="contractCard">CDD</div></li></ul>
"""

DETAIL = """<script type="application/ld&#x2B;json">{"@context":"https://schema.org","@type":"JobPosting",
"description":"<h2>Missions</h2><p>Administration Azure AD et Microsoft 365.</p>","hiringOrganization":{"name":"Acme"}}</script>"""


def config(**preferences):
    cfg = copy.deepcopy(DEFAUTS)
    cfg["salaire"]["minimum_annuel"] = 38000
    cfg["preferences"].update(
        titres=["administrateur system", "administrateur 365"],
        competences={"azure ad|entra id": 15, "microsoft 365|office 365": 15, "powershell": 6},
        experience_max_ans=5,
    )
    cfg["preferences"]["exclusions"] = {"titre": ["senior", "stage"], "partout": [], "entreprises": ["Mauvaise Boîte"]}
    cfg["preferences"].update(preferences)
    return cfg


class Texte(unittest.TestCase):
    def test_salaires(self):
        self.assertEqual(analyser_salaire("45 000 - 60 000 € / an"), (45000, 60000))
        self.assertEqual(analyser_salaire("2 500 - 3 000 € / mois"), (30000, 36000))
        self.assertEqual(analyser_salaire("De 40 000 € à 50 000 € par an"), (40000, 50000))
        self.assertEqual(analyser_salaire("35-45k€"), (35000, 45000))
        self.assertEqual(analyser_salaire("42K€ brut annuel"), (42000, 42000))
        self.assertEqual(analyser_salaire("À partir de 3 000 € par mois"), (36000, 36000))
        self.assertEqual(analyser_salaire("400 € / jour"), (87200, 87200))
        self.assertEqual(analyser_salaire("45 000 € sur 13 mois"), (45000, 45000))
        self.assertIsNone(analyser_salaire("Selon profil"))
        self.assertIsNone(analyser_salaire("Poste basé à Paris 15, équipe de 12 personnes"))

    def test_mots(self):
        titre = normaliser("Administrateur Systèmes & Réseaux Confirmé H/F")
        self.assertTrue(contient_mots(titre, "administrateur system"))
        self.assertFalse(contient_mots(titre, "administrateur 365"))
        texte = normaliser("Gestion d'Entra ID, des firewalls et d'Office 365.")
        self.assertTrue(contient_un_synonyme(texte, "azure ad|entra id"))
        self.assertTrue(contient_un_synonyme(texte, "firewall"))
        self.assertFalse(contient_un_synonyme(normaliser("azure administrator"), "azure ad"))

    def test_experience(self):
        self.assertEqual(annees_experience_demandees(normaliser("Vous avez 8 ans d'expérience minimum")), 8)
        self.assertEqual(annees_experience_demandees(normaliser("Expérience de 2 à 3 ans souhaitée")), 2)
        self.assertEqual(annees_experience_demandees(normaliser("minimum 5 ans d’expérience sur un poste similaire")), 5)
        self.assertIsNone(annees_experience_demandees(normaliser("Entreprise créée il y a 20 ans")))


class HelloWork(unittest.TestCase):
    def test_resultats(self):
        offres = hellowork.lire_resultats(PAGE)
        self.assertEqual([o.id for o in offres], ["111", "222"])
        premiere = offres[0]
        self.assertEqual(premiere.titre, "Administrateur Systèmes et Réseaux H/F")
        self.assertEqual((premiere.entreprise, premiere.lieu, premiere.contrat), ("Acme", "Paris - 75", "CDI"))
        self.assertEqual(analyser_salaire(premiere.salaire), (45000, 60000))
        self.assertEqual(premiere.url, "https://www.hellowork.com/fr-fr/emplois/111.html")
        self.assertEqual(premiere.date, "il y a 11 heures")

    def test_detail(self):
        offre = Offre("hellowork", "111", "u", "t")
        hellowork.lire_detail(DETAIL, offre)
        self.assertEqual(offre.description, "Missions Administration Azure AD et Microsoft 365.")
        self.assertEqual(offre.entreprise, "Acme")

    def test_url(self):
        url = hellowork.url_recherche("admin 365", DEFAUTS["recherche"], 2)
        self.assertIn("k=admin+365", url)
        self.assertIn("c=CDI", url)
        self.assertIn("p=2", url)


class Score(unittest.TestCase):
    def offre(self, **champs):
        base = dict(site="hellowork", id="1", url="u", titre="Administrateur Systèmes et Réseaux H/F", entreprise="Acme",
                    contrat="CDI", salaire="45 000 - 60 000 € / an", description="Azure AD, Microsoft 365 et PowerShell.")
        base.update(champs)
        return Offre(**base)

    def test_bonne_offre(self):
        resultat = evaluer(self.offre(), config())
        self.assertTrue(resultat.retenue)
        self.assertEqual(resultat.score, 76)

    def test_exclusions(self):
        self.assertFalse(evaluer(self.offre(titre="Administrateur Systèmes Senior"), config()).retenue)
        self.assertFalse(evaluer(self.offre(contrat="CDD"), config()).retenue)
        self.assertFalse(evaluer(self.offre(salaire="28 000 - 32 000 € / an"), config()).retenue)
        self.assertFalse(evaluer(self.offre(entreprise="La Mauvaise Boîte SAS"), config()).retenue)
        self.assertFalse(evaluer(self.offre(description="10 ans d'expérience exigés. Azure AD."), config()).retenue)

    def test_salaire_absent(self):
        self.assertTrue(evaluer(self.offre(salaire=""), config()).retenue)
        cfg = config()
        cfg["salaire"]["accepter_sans_salaire"] = False
        self.assertFalse(evaluer(self.offre(salaire=""), cfg).retenue)

    def test_indispensables(self):
        cfg = config(indispensables=["azure ad|entra id"])
        self.assertTrue(evaluer(self.offre(), cfg).retenue)
        self.assertFalse(evaluer(self.offre(description="Linux et Cisco uniquement."), cfg).retenue)

    def test_intitule_sans_rapport(self):
        resultat = evaluer(self.offre(titre="Chef de projet", description="Un peu de PowerShell."), config())
        self.assertFalse(resultat.retenue)


if __name__ == "__main__":
    unittest.main()
