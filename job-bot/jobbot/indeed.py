"""Indeed : recherche et candidature simplifiée, uniquement via ton navigateur.

EXPÉRIMENTAL. Indeed bloque les accès automatiques depuis un serveur : ce module
n'a pas pu être essayé sur le site réel. Il passe la main dès qu'il a un doute.
"""
from __future__ import annotations

import random
import re
import urllib.parse

from .modeles import Offre
from .navigateur import attendre_si_bloque

BASE = "https://fr.indeed.com"
ANCIENNETE = {"jour": "1", "semaine": "7", "mois": "14"}
ENVOI_OK = re.compile(r"candidature a (bien )?été envoyée|votre candidature a été|application has been submitted", re.I)
BOUTON_ENVOI = re.compile(r"déposer (ma|votre) candidature|envoyer (ma|votre) candidature|submit your application", re.I)
BOUTON_SUITE = re.compile(r"^(continuer|suivant|continue)$", re.I)

_LIRE_CARTES = """() => {
  const fiche = j => ({id: j.jobkey, titre: j.displayTitle || j.title || '', entreprise: j.company || '',
    lieu: j.formattedLocation || '', salaire: (j.salarySnippet && j.salarySnippet.text) || '',
    simple: !!j.indeedApplyEnabled, date: j.formattedRelativeTime || '',
    contrat: (j.jobTypes || []).join(', ')});
  try {
    const m = window.mosaic.providerData['mosaic-provider-jobcards'].metaData.mosaicProviderJobCardsModel.results;
    if (m && m.length) return m.map(fiche);
  } catch (e) {}
  return [...document.querySelectorAll('a[data-jk]')].map(a => {
    const carte = a.closest('.job_seen_beacon, li') || a;
    const t = s => { const e = carte.querySelector(s); return e ? e.innerText.trim() : ''; };
    return {id: a.getAttribute('data-jk'), titre: a.innerText.trim(), entreprise: t('[data-testid="company-name"]'),
      lieu: t('[data-testid="text-location"]'), salaire: t('.salary-snippet-container, [class*="salary"]'),
      simple: /candidature simplifi|easily apply/i.test(carte.innerText), date: '', contrat: ''};
  });
}"""


def url_recherche(mots_cles: str, recherche: dict, page: int) -> str:
    params = {"q": mots_cles, "l": recherche["lieu"], "radius": recherche["rayon_km"], "sort": "date",
              "start": (page - 1) * 10}
    if recherche["anciennete"] in ANCIENNETE:
        params["fromage"] = ANCIENNETE[recherche["anciennete"]]
    return f"{BASE}/jobs?" + urllib.parse.urlencode(params)


def chercher(page, cfg: dict, deja_vues, demander, journal=print) -> list[Offre]:
    recherche = cfg["recherche"]
    trouvees: dict[str, Offre] = {}
    for mots in recherche["mots_cles"]:
        for numero in range(1, recherche["pages_max"] + 1):
            page.goto(url_recherche(mots, recherche, numero), wait_until="domcontentloaded")
            attendre_si_bloque(page, demander)
            page.wait_for_timeout(random.randint(2000, 4000))
            cartes = [c for c in page.evaluate(_LIRE_CARTES) if c.get("id")]
            nouvelles = 0
            for c in cartes:
                offre = Offre("indeed", c["id"], f"{BASE}/viewjob?jk={c['id']}", c["titre"], c["entreprise"],
                              c["lieu"], c["contrat"], c["salaire"], c["date"], candidature_simplifiee=c["simple"])
                if offre.cle not in trouvees and not deja_vues(offre.cle):
                    trouvees[offre.cle] = offre
                    nouvelles += 1
            journal(f"  Indeed « {mots} » page {numero} : {len(cartes)} offres, {nouvelles} nouvelles")
            if len(cartes) < 10:
                break
    return list(trouvees.values())


def completer(page, offre: Offre, demander) -> None:
    page.goto(offre.url, wait_until="domcontentloaded")
    attendre_si_bloque(page, demander)
    description = page.locator("#jobDescriptionText")
    try:
        description.first.wait_for(timeout=10000)
        offre.description = " ".join(description.first.inner_text().split())
    except Exception:
        pass
    page.wait_for_timeout(random.randint(1500, 3500))


def postuler(page, offre, cfg: dict, cv, demander) -> tuple[str, str]:
    """Candidature simplifiée Indeed. Renvoie (statut, note)."""
    mode = cfg["candidature"]["mode"]
    page.goto(offre["url"], wait_until="domcontentloaded")
    attendre_si_bloque(page, demander)
    bouton = page.locator("#indeedApplyButton, button:has-text('Postuler maintenant'), button:has-text('Candidature simplifiée')")
    try:
        bouton.first.wait_for(timeout=10000)
    except Exception:
        return "externe", "pas de candidature simplifiée, à faire sur le site du recruteur"
    if mode == "simulation":
        return "nouvelle", "simulation : candidature simplifiée disponible, rien n'a été envoyé"
    pages_avant = len(page.context.pages)
    bouton.first.click()
    page.wait_for_timeout(4000)
    if len(page.context.pages) > pages_avant:
        page = page.context.pages[-1]

    for _ in range(12):
        attendre_si_bloque(page, demander)
        if "post-apply" in page.url or ENVOI_OK.search(page.locator("body").inner_text()):
            return "envoyee", "candidature envoyée"
        vides = page.evaluate(
            """() => [...document.querySelectorAll('input[required], textarea[required], select[required], [aria-required="true"]')]
                .filter(e => e.offsetParent !== null && !e.value && e.type !== 'radio' && e.type !== 'checkbox' && e.type !== 'file')
                .length"""
        )
        if vides:
            if mode == "auto":
                return "a_completer", "questions du recruteur sans réponse"
            demander("   Indeed pose des questions. Réponds dans le navigateur (sans envoyer) puis appuie sur Entrée.")
        envoi = page.get_by_role("button", name=BOUTON_ENVOI)
        suite = page.get_by_role("button", name=BOUTON_SUITE)
        if envoi.count():
            if mode == "confirmation" and demander("   Dernière étape. Envoyer ? [o]ui / [n]on : ").strip().lower() not in ("o", "oui", "y"):
                return "passee", "refusée par toi"
            envoi.first.click()
        elif suite.count():
            suite.first.click()
        else:
            if mode == "auto":
                return "a_verifier", "étape inconnue : vérifie dans « Mes candidatures »"
            demander("   Je ne reconnais pas cette étape. Termine dans le navigateur puis appuie sur Entrée.")
        page.wait_for_timeout(random.randint(2500, 4500))
    return "a_verifier", "envoi non confirmé par la page : vérifie dans « Mes candidatures »"
