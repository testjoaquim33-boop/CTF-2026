"""Lecture de config.toml."""
from __future__ import annotations

import tomllib
from pathlib import Path

DEFAUTS = {
    "candidat": {"prenom": "", "nom": "", "email": "", "telephone": "", "cv": "CV.pdf"},
    "recherche": {
        "mots_cles": ["administrateur systèmes et réseaux"],
        "lieu": "Île-de-France",
        "rayon_km": 20,
        "contrats": ["CDI"],
        "anciennete": "semaine",
        "pages_max": 3,
        "sites": ["hellowork", "indeed"],
    },
    "salaire": {"minimum_annuel": 0, "maximum_annuel": 0, "accepter_sans_salaire": True},
    "preferences": {
        "score_minimum": 50,
        "experience_max_ans": 0,
        "titres": [],
        "indispensables": [],
        "competences": {},
        "exclusions": {"titre": [], "partout": [], "entreprises": []},
    },
    "candidature": {
        "mode": "confirmation",
        "max_par_session": 10,
        "pause_min_s": 20,
        "pause_max_s": 60,
        "message": "",
    },
    "navigateur": {"canal": "chrome", "profil": "profil_navigateur"},
}

MODES = ("simulation", "confirmation", "auto")


class ErreurConfig(Exception):
    pass


def _fusionner(base: dict, ajout: dict) -> dict:
    resultat = dict(base)
    for cle, valeur in ajout.items():
        if isinstance(valeur, dict) and isinstance(resultat.get(cle), dict) and cle != "competences":
            resultat[cle] = _fusionner(resultat[cle], valeur)
        else:
            resultat[cle] = valeur
    return resultat


def charger(chemin: str | Path) -> dict:
    chemin = Path(chemin)
    if not chemin.exists():
        raise ErreurConfig(
            f"Fichier {chemin} introuvable. Copie config.exemple.toml en config.toml puis remplis-le."
        )
    with chemin.open("rb") as fichier:
        try:
            lu = tomllib.load(fichier)
        except tomllib.TOMLDecodeError as erreur:
            raise ErreurConfig(f"{chemin} contient une erreur de syntaxe : {erreur}") from erreur
    cfg = _fusionner(DEFAUTS, lu)
    cfg["_dossier"] = chemin.resolve().parent
    if cfg["candidature"]["mode"] not in MODES:
        raise ErreurConfig(f"candidature.mode doit valoir l'une de ces valeurs : {', '.join(MODES)}")
    return cfg


def verifier_candidat(cfg: dict) -> Path:
    """Contrôle les informations nécessaires pour postuler et renvoie le chemin du CV."""
    candidat = cfg["candidat"]
    manquants = [c for c in ("prenom", "nom", "email") if not candidat[c] or "exemple.com" in candidat[c]]
    if manquants or candidat["prenom"] == "Prénom":
        raise ErreurConfig("Remplis la section [candidat] de config.toml (prénom, nom, email).")
    cv = Path(candidat["cv"])
    if not cv.is_absolute():
        cv = cfg["_dossier"] / cv
    if not cv.exists():
        raise ErreurConfig(f"CV introuvable : {cv}. Corrige candidat.cv dans config.toml.")
    return cv
