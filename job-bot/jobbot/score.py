"""Compare une offre aux préférences et lui donne un score sur 100."""
from __future__ import annotations

from .modeles import Evaluation, Offre
from .texte import (
    analyser_salaire,
    annees_experience_demandees,
    contient_expression,
    contient_mots,
    contient_un_synonyme,
    normaliser,
)

POINTS_TITRE = 40
PLAFOND_COMPETENCES = 60


def evaluer(offre: Offre, cfg: dict) -> Evaluation:
    pref = cfg["preferences"]
    salaire = cfg["salaire"]
    titre = normaliser(offre.titre)
    texte = normaliser(f"{offre.titre} {offre.description}")

    def refus(raison: str) -> Evaluation:
        return Evaluation(0, False, [f"écartée : {raison}"])

    for mot in pref["exclusions"]["titre"]:
        if contient_mots(titre, mot):
            return refus(f"« {mot} » dans l'intitulé")
    for mot in pref["exclusions"]["partout"]:
        if contient_expression(texte, mot):
            return refus(f"« {mot} » dans l'annonce")
    entreprise = normaliser(offre.entreprise)
    for nom in pref["exclusions"]["entreprises"]:
        if normaliser(nom) and normaliser(nom) in entreprise:
            return refus(f"entreprise exclue ({offre.entreprise})")

    voulus = [normaliser(c) for c in cfg["recherche"]["contrats"]]
    if voulus and offre.contrat and not any(c in normaliser(offre.contrat) for c in voulus):
        return refus(f"contrat {offre.contrat}")

    raisons: list[str] = []
    fourchette = analyser_salaire(offre.salaire) if offre.salaire else None
    if fourchette:
        bas, haut = fourchette
        if salaire["minimum_annuel"] and haut < salaire["minimum_annuel"]:
            return refus(f"salaire trop bas ({offre.salaire})")
        if salaire["maximum_annuel"] and bas > salaire["maximum_annuel"]:
            return refus(f"salaire au-dessus de ta fourchette ({offre.salaire})")
        raisons.append(f"salaire {bas}-{haut} €/an")
    elif not salaire["accepter_sans_salaire"]:
        return refus("salaire non indiqué")
    else:
        raisons.append("salaire non indiqué")

    if pref["experience_max_ans"]:
        demande = annees_experience_demandees(texte)
        if demande and demande > pref["experience_max_ans"]:
            return refus(f"{demande} ans d'expérience demandés")

    if offre.description and pref["indispensables"]:
        if not any(contient_un_synonyme(texte, m) for m in pref["indispensables"]):
            return refus("aucune compétence indispensable citée")

    score = 0
    titres_ok = [t for t in pref["titres"] if contient_mots(titre, t)]
    if titres_ok:
        score += POINTS_TITRE
        raisons.append(f"intitulé : {titres_ok[0]}")
    trouvees = [(nom, poids) for nom, poids in pref["competences"].items() if contient_un_synonyme(texte, nom)]
    trouvees.sort(key=lambda paire: -paire[1])
    score += min(PLAFOND_COMPETENCES, sum(poids for _, poids in trouvees))
    if trouvees:
        raisons.append("compétences : " + ", ".join(nom.split("|")[0] for nom, _ in trouvees[:8]))
    score = min(100, score)
    return Evaluation(score, score >= pref["score_minimum"], raisons)
