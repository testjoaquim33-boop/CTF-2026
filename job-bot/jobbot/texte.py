"""Outils de texte : normalisation, recherche de mots, lecture des salaires."""
from __future__ import annotations

import html
import re
import unicodedata


def normaliser(texte: str) -> str:
    """Minuscules, sans accents, espaces simplifiés."""
    texte = html.unescape(texte or "")
    texte = unicodedata.normalize("NFKD", texte)
    texte = "".join(c for c in texte if not unicodedata.combining(c))
    texte = texte.lower().replace("’", "'")
    return re.sub(r"\s+", " ", texte).strip()


def sans_balises(source: str) -> str:
    """Retire les balises HTML d'une description."""
    source = re.sub(r"<(script|style)\b.*?</\1>", " ", source or "", flags=re.S | re.I)
    source = re.sub(r"<[^>]+>", " ", source)
    return re.sub(r"\s+", " ", html.unescape(source)).strip()


def contient_expression(texte_norm: str, expression: str) -> bool:
    """Vrai si l'expression exacte est présente (un « s » final est toléré)."""
    expr = normaliser(expression)
    if not expr:
        return False
    motif = r"(?<![a-z0-9])" + re.escape(expr) + r"s?(?![a-z0-9])"
    return re.search(motif, texte_norm) is not None


def contient_un_synonyme(texte_norm: str, synonymes: str) -> bool:
    """« azure ad|entra id » : vrai si l'un des synonymes est présent."""
    return any(contient_expression(texte_norm, s) for s in synonymes.split("|"))


def contient_mots(texte_norm: str, expression: str) -> bool:
    """Vrai si chaque mot de l'expression est le début d'un mot du texte.

    « administrateur system » reconnaît « Administrateur Systèmes & Réseaux ».
    """
    mots = re.findall(r"[a-z0-9+#]+", texte_norm)
    cherches = re.findall(r"[a-z0-9+#]+", normaliser(expression))
    return bool(cherches) and all(any(m.startswith(c) for m in mots) for c in cherches)


_NOMBRE = r"(\d{1,3}(?:[ .]\d{3})+|\d+(?:[.,]\d+)?)\s*(k)?"
_DEVISE = r"(?:€|euros?|eur(?![a-z]))"
_PLAGE = re.compile(_NOMBRE + r"\s*" + _DEVISE + r"?\s*(?:-|–|—|a|et)\s*" + _NOMBRE + r"\s*(" + _DEVISE + r")?")
_SEUL = re.compile(_NOMBRE + r"\s*(" + _DEVISE + r")?")
_UNITES = (
    (r"\b(an|ans|annee|annuel|annuelle|annuels)\b", 1),
    (r"\b(mois|mensuel|mensuelle|mensuels)\b", 12),
    (r"\b(jour|jours|journalier)\b", 218),
    (r"\b(heure|heures|horaire)\b", 1607),
)


def _valeur(nombre: str, kilo: str | None) -> float:
    if re.fullmatch(r"\d{1,3}(?:[ .]\d{3})+", nombre):
        valeur = float(re.sub(r"[ .]", "", nombre))
    else:
        valeur = float(nombre.replace(",", "."))
    return valeur * 1000 if kilo else valeur


def _facteur(suite: str, valeur: float) -> int:
    if valeur >= 10000:
        return 1  # un montant pareil est forcément annuel (« 45 000 € sur 13 mois »)
    suite = re.sub(r"sur \d+ mois", " ", suite)
    for motif, facteur in _UNITES:
        if re.search(motif, suite):
            return facteur
    if valeur >= 1000:
        return 12
    if valeur >= 100:
        return 218
    return 1607


def analyser_salaire(texte: str) -> tuple[int, int] | None:
    """Renvoie (minimum, maximum) en euros bruts par an, ou None si illisible.

    Exemples : « 45 000 - 60 000 € / an », « 2 500 € par mois », « 35-45k€ ».
    """
    t = normaliser(texte)
    plage = _PLAGE.search(t)
    if plage and (plage.group(2) or plage.group(4) or plage.group(5)):
        bas = _valeur(plage.group(1), plage.group(2))
        haut = _valeur(plage.group(3), plage.group(4))
        if plage.group(4) and not plage.group(2) and bas < 1000:
            bas *= 1000
        facteur = _facteur(t[plage.end():plage.end() + 30], haut)
        bas, haut = sorted((bas * facteur, haut * facteur))
        return int(bas), int(haut)
    for seul in _SEUL.finditer(t):
        if not (seul.group(2) or seul.group(3)):
            continue
        valeur = _valeur(seul.group(1), seul.group(2))
        annuel = int(valeur * _facteur(t[seul.end():seul.end() + 30], valeur))
        return annuel, annuel
    return None


_EXPERIENCE = re.compile(
    r"(\d{1,2})\s*(?:(?:a|-|ou)\s*\d{1,2}\s*)?an(?:s|nees?)?\s+(?:minimum\s+)?(?:d'|d |de )\s*exp"
    r"|exp[a-z]*\s+(?:[a-z']+\s+){0,6}?(?:de\s+|d')?(?:au moins\s+|minimum\s+)?(\d{1,2})\s*(?:a\s*\d{1,2}\s*)?ans"
)


def annees_experience_demandees(texte_norm: str) -> int | None:
    """Plus grand nombre d'années d'expérience exigé dans le texte, si trouvé."""
    trouves = [int(a or b) for a, b in _EXPERIENCE.findall(texte_norm)]
    trouves = [n for n in trouves if 0 < n <= 20]
    return max(trouves) if trouves else None
