"""Suivi des offres et des candidatures dans un fichier SQLite."""
from __future__ import annotations

import csv
import sqlite3
from datetime import datetime
from pathlib import Path

from .modeles import Evaluation, Offre

# Statuts : nouvelle, ecartee, envoyee, a_verifier, a_completer, externe, passee, erreur
COLONNES = ["cle", "site", "id", "url", "titre", "entreprise", "lieu", "contrat", "salaire", "score", "raisons", "statut", "maj"]


class Suivi:
    def __init__(self, chemin: str | Path):
        self.base = sqlite3.connect(str(chemin))
        self.base.row_factory = sqlite3.Row
        self.base.execute(
            "CREATE TABLE IF NOT EXISTS offres (cle TEXT PRIMARY KEY, site TEXT, id TEXT, url TEXT, titre TEXT,"
            " entreprise TEXT, lieu TEXT, contrat TEXT, salaire TEXT, score INTEGER, raisons TEXT, statut TEXT, maj TEXT)"
        )
        self.base.commit()

    def connue(self, cle: str) -> bool:
        return self.base.execute("SELECT 1 FROM offres WHERE cle = ?", (cle,)).fetchone() is not None

    def enregistrer(self, offre: Offre, evaluation: Evaluation) -> None:
        statut = "nouvelle" if evaluation.retenue else "ecartee"
        self.base.execute(
            "INSERT OR IGNORE INTO offres VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (offre.cle, offre.site, offre.id, offre.url, offre.titre, offre.entreprise, offre.lieu, offre.contrat,
             offre.salaire, evaluation.score, evaluation.resume, statut, _maintenant()),
        )
        self.base.commit()

    def changer_statut(self, cle: str, statut: str, note: str = "") -> None:
        if note:
            self.base.execute(
                "UPDATE offres SET statut = ?, maj = ?, raisons = raisons || ' ; ' || ? WHERE cle = ?",
                (statut, _maintenant(), note, cle),
            )
        else:
            self.base.execute("UPDATE offres SET statut = ?, maj = ? WHERE cle = ?", (statut, _maintenant(), cle))
        self.base.commit()

    def a_postuler(self, score_minimum: int, limite: int, sites: list[str]) -> list[sqlite3.Row]:
        marques = ",".join("?" for _ in sites)
        return self.base.execute(
            f"SELECT * FROM offres WHERE statut = 'nouvelle' AND score >= ? AND site IN ({marques})"
            " ORDER BY score DESC, maj DESC LIMIT ?",
            (score_minimum, *sites, limite),
        ).fetchall()

    def toutes(self) -> list[sqlite3.Row]:
        return self.base.execute("SELECT * FROM offres ORDER BY score DESC, maj DESC").fetchall()

    def exporter_csv(self, chemin: str | Path) -> None:
        with open(chemin, "w", newline="", encoding="utf-8-sig") as fichier:
            sortie = csv.writer(fichier, delimiter=";")
            sortie.writerow(COLONNES)
            for ligne in self.toutes():
                sortie.writerow([ligne[c] for c in COLONNES])


def _maintenant() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M")
