"""HelloWork : recherche d'offres (pages publiques) et candidature (navigateur)."""
from __future__ import annotations

import json
import random
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

from .modeles import Offre
from .texte import sans_balises

BASE = "https://www.hellowork.com"
AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
CONTRATS = {"cdi": "CDI", "cdd": "CDD", "interim": "Travail_temp", "stage": "Stage",
            "alternance": "Alternance", "freelance": "Freelance", "independant": "Independant"}
ANCIENNETE = {"jour": "d", "semaine": "w", "mois": "m", "tout": "all"}

FORMULAIRE = "#offer-detail-main-step-form"
ENVOI_OK = re.compile(r"candidature (a bien été |a été |est |bien )?(envoyée|transmise|enregistrée)|merci pour votre candidature", re.I)


def telecharger(url: str, essais: int = 2) -> str:
    requete = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept-Language": "fr-FR,fr;q=0.9"})
    for essai in range(essais):
        try:
            with urllib.request.urlopen(requete, timeout=30) as reponse:
                return reponse.read().decode("utf-8", errors="replace")
        except (urllib.error.URLError, TimeoutError):
            if essai == essais - 1:
                raise
            time.sleep(3)
    return ""


def url_recherche(mots_cles: str, recherche: dict, page: int) -> str:
    params = [("k", mots_cles), ("l", recherche["lieu"]), ("ray", str(recherche["rayon_km"])),
              ("st", "date"), ("d", ANCIENNETE.get(recherche["anciennete"], "w")), ("p", str(page))]
    for contrat in recherche["contrats"]:
        code = CONTRATS.get(contrat.lower())
        if code:
            params.append(("c", code))
    return f"{BASE}/fr-fr/emploi/recherche.html?" + urllib.parse.urlencode(params)


class _Cartes(HTMLParser):
    """Lit les cartes d'offres d'une page de résultats."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.offres: list[Offre] = []
        self._offre: Offre | None = None
        self._champ: str | None = None

    def handle_starttag(self, balise, attributs):
        a = dict(attributs)
        if balise == "li" and a.get("data-id-storage-item-id"):
            identifiant = a["data-id-storage-item-id"]
            self._offre = Offre("hellowork", identifiant, f"{BASE}/fr-fr/emplois/{identifiant}.html", "")
            self.offres.append(self._offre)
            return
        if self._offre is None:
            return
        if balise == "input" and a.get("name") == "company" and not self._offre.entreprise:
            self._offre.entreprise = a.get("value") or ""
        elif balise == "input" and a.get("name") in ("title", "offerTitle") and not self._offre.titre:
            self._offre.titre = a.get("value") or ""
        elif balise == "a" and a.get("data-cy") == "offerTitle":
            if not self._offre.titre:
                self._offre.titre = (a.get("title") or "").rsplit(" - ", 1)[0]
        elif a.get("data-cy") == "localisationCard":
            self._champ = "lieu"
        elif a.get("data-cy") == "contractCard":
            self._champ = "contrat"

    def handle_data(self, donnees):
        if self._offre is None:
            return
        texte = " ".join(donnees.split())
        if not texte:
            return
        if self._champ:
            setattr(self._offre, self._champ, texte)
            self._champ = None
        elif "€" in texte and not self._offre.salaire:
            self._offre.salaire = texte
        elif texte.startswith("il y a") and not self._offre.date:
            self._offre.date = texte


def lire_resultats(page_html: str) -> list[Offre]:
    lecteur = _Cartes()
    lecteur.feed(page_html)
    return [o for o in lecteur.offres if o.titre]


def lire_detail(page_html: str, offre: Offre) -> None:
    """Complète l'offre avec la description publiée dans la page (bloc JobPosting)."""
    for bloc in re.findall(r'<script type="application/ld(?:\+|&#x2B;)json">(.*?)</script>', page_html, re.S):
        try:
            donnees = json.loads(bloc, strict=False)
        except ValueError:
            continue
        if isinstance(donnees, dict) and donnees.get("@type") == "JobPosting":
            offre.description = sans_balises(donnees.get("description") or "")
            if not offre.entreprise:
                offre.entreprise = (donnees.get("hiringOrganization") or {}).get("name", "")
            return


def chercher(cfg: dict, deja_vues=lambda cle: False, journal=print) -> list[Offre]:
    """Parcourt les résultats pour chaque mot-clé et renvoie les offres nouvelles."""
    recherche = cfg["recherche"]
    trouvees: dict[str, Offre] = {}
    for mots in recherche["mots_cles"]:
        for page in range(1, recherche["pages_max"] + 1):
            offres = lire_resultats(telecharger(url_recherche(mots, recherche, page)))
            nouvelles = [o for o in offres if o.cle not in trouvees and not deja_vues(o.cle)]
            journal(f"  HelloWork « {mots} » page {page} : {len(offres)} offres, {len(nouvelles)} nouvelles")
            for offre in nouvelles:
                trouvees[offre.cle] = offre
            if len(offres) < 10:
                break
            time.sleep(random.uniform(1.0, 2.5))
    return list(trouvees.values())


def completer(offre: Offre) -> None:
    lire_detail(telecharger(offre.url), offre)
    time.sleep(random.uniform(0.8, 2.0))


# ---------------------------------------------------------------- candidature

def _refuser_cookies(page) -> None:
    """Ferme le bandeau de cookies en choisissant « Continuer sans accepter »."""
    try:
        bouton = page.get_by_text("Continuer sans accepter")
        if bouton.count() and bouton.first.is_visible():
            bouton.first.click()
            page.wait_for_timeout(500)
    except Exception:
        pass


def _remplir_si_vide(page, selecteur: str, valeur: str) -> None:
    champ = page.locator(selecteur)
    if valeur and champ.count() and champ.first.is_visible() and not champ.first.input_value():
        champ.first.fill(valeur)


def _champs_obligatoires_vides(page) -> list[str]:
    """Noms des champs obligatoires visibles encore vides dans le formulaire."""
    return page.evaluate(
        """() => [...document.querySelectorAll('#offer-detail-step-frame [required]')]
            .filter(e => e.offsetParent !== null || e.type === 'checkbox' || e.type === 'radio' || e.type === 'file')
            .filter(e => e.type === 'checkbox' || e.type === 'radio'
                ? !document.querySelector(`[name="${e.name}"]:checked`)
                : e.type === 'file' ? false : !e.value)
            .map(e => e.name || e.id)"""
    )


def postuler(page, offre, cfg: dict, cv, demander) -> tuple[str, str]:
    """Remplit puis envoie le formulaire HelloWork. Renvoie (statut, note).

    `demander(question)` pose une question dans le terminal et renvoie la réponse.
    """
    candidat, reglages = cfg["candidat"], cfg["candidature"]
    mode = reglages["mode"]
    page.goto(offre["url"], wait_until="domcontentloaded")
    _refuser_cookies(page)
    if page.locator("#postuler").count() == 0:
        return "externe", "pas de formulaire HelloWork sur cette offre"
    page.locator("#postuler").scroll_into_view_if_needed()
    try:
        page.locator(FORMULAIRE).wait_for(state="attached", timeout=20000)
    except Exception:
        return "externe", "candidature sur le site du recruteur, à faire à la main"
    page.wait_for_timeout(2500)  # le formulaire charge encore ses sous-parties (CV, conditions)
    _refuser_cookies(page)

    # Le dépôt du CV recharge le formulaire : on le fait donc avant de remplir les champs,
    # et seulement si le site n'a pas déjà un CV pour toi.
    cv_present = "() => { const c = document.querySelector('[name=JweHashResume]'); return !!(c && c.value); }"
    fichier = page.locator("#offer-detail-step-frame input[type=file]")
    try:
        fichier.first.wait_for(state="attached", timeout=8000)
    except Exception:
        fichier = None  # pas de champ de dépôt sur ce formulaire
    if fichier is not None and not page.evaluate(cv_present):
        fichier.first.set_input_files(str(cv))
        try:
            page.wait_for_function(cv_present, timeout=30000)
        except Exception:
            return "erreur", "le dépôt du CV n'a pas abouti (format ou poids refusé ?)"
        page.wait_for_timeout(1500)

    if mode != "simulation" and page.locator("#Answer_CGU").locator("visible=true").count():
        # Cette case « J'accepte de créer un compte » n'apparaît que hors connexion.
        return "non_connecte", "tu n'es pas connecté à HelloWork : lance d'abord « python -m jobbot connexion »"

    message = reglages["message"].strip()
    message = message.replace("{poste}", offre["titre"]).replace("{entreprise}", offre["entreprise"] or "votre entreprise")[:2900]
    for _ in range(2):  # le site recharge parfois le formulaire : on vérifie et on recommence une fois
        _remplir_si_vide(page, "#Answer_Firstname_Funnel", candidat["prenom"])
        _remplir_si_vide(page, "#Answer_LastName_Funnel", candidat["nom"])
        _remplir_si_vide(page, "#Answer_Email_Funnel", candidat["email"])
        _remplir_si_vide(page, "#offer-detail-step-frame input[type=tel]", candidat["telephone"])
        zone = page.locator("#Answer_MotivationLetter_Funnel")
        if message and zone.count() and not zone.first.input_value():
            if not zone.first.is_visible():
                page.locator("[data-cy=motivationFieldButton]").first.click()
            zone.first.fill(message)
        cgu = page.locator("#Answer_CGU").locator("visible=true")
        if cgu.count() and not cgu.first.is_checked():
            cgu.first.check()
        page.wait_for_timeout(1200)
        if not _champs_obligatoires_vides(page):
            break

    for etape in range(1, 6):
        manquants = _champs_obligatoires_vides(page)
        if manquants:
            if mode == "auto":
                return "a_completer", f"questions du recruteur sans réponse : {', '.join(manquants)}"
            if mode == "simulation":
                return "nouvelle", f"simulation : formulaire rempli, il resterait à compléter {', '.join(manquants)}"
            demander(f"   Le recruteur pose des questions ({', '.join(manquants)}). Réponds dans le navigateur puis appuie sur Entrée.")
        if mode == "simulation":
            return "nouvelle", "simulation : formulaire rempli, rien n'a été envoyé"
        if mode == "confirmation" and etape == 1:
            if demander("   Formulaire prêt. Envoyer ? [o]ui / [n]on : ").strip().lower() not in ("o", "oui", "y"):
                return "passee", "refusée par toi"
        bouton = page.locator(f"button[type=submit][form='{FORMULAIRE[1:]}'], #offer-detail-step-frame button[type=submit]")
        if bouton.count() == 0:
            break
        bouton.first.click()
        page.wait_for_timeout(4000)
        if ENVOI_OK.search(page.locator("body").inner_text()):
            return "envoyee", "candidature envoyée"
        if page.locator("#offer-detail-step-frame button[type=submit]").count() == 0:
            break
    return "a_verifier", "envoi non confirmé par la page : vérifie dans « Mes candidatures »"
