"""Commandes : chercher, connexion, postuler, bilan."""
from __future__ import annotations

import argparse
import random
import sys
import time
from collections import Counter
from pathlib import Path

from . import hellowork, indeed
from .config import ErreurConfig, charger, verifier_candidat
from .navigateur import fermer, ouvrir
from .score import evaluer
from .stockage import Suivi

LIBELLES = {
    "nouvelle": "à postuler", "ecartee": "écartées", "envoyee": "candidatures envoyées",
    "a_verifier": "envois à vérifier", "a_completer": "questions du recruteur à remplir à la main",
    "externe": "à faire sur le site du recruteur", "passee": "passées", "erreur": "en erreur",
}


def _demander(question: str) -> str:
    try:
        return input(question)
    except EOFError:
        return ""


def _evaluer_et_stocker(offres, cfg, suivi, completer) -> list:
    """Écarte d'abord sur l'intitulé, puis lit l'annonce complète des offres restantes."""
    retenues = []
    for offre in offres:
        evaluation = evaluer(offre, cfg)
        if evaluation.raisons and evaluation.raisons[0].startswith("écartée"):
            suivi.enregistrer(offre, evaluation)
            continue
        try:
            completer(offre)
        except Exception as erreur:  # une annonce illisible ne doit pas arrêter la recherche
            print(f"  Annonce illisible ({offre.url}) : {erreur}")
        evaluation = evaluer(offre, cfg)
        suivi.enregistrer(offre, evaluation)
        if evaluation.retenue:
            retenues.append((offre, evaluation))
    return retenues


def commande_chercher(cfg, suivi, args) -> int:
    sites = args.site or cfg["recherche"]["sites"]
    retenues = []
    if "hellowork" in sites:
        print("Recherche sur HelloWork…")
        try:
            offres = hellowork.chercher(cfg, suivi.connue)
            retenues += _evaluer_et_stocker(offres, cfg, suivi, hellowork.completer)
        except Exception as erreur:
            print(f"  HelloWork a échoué : {erreur}")
    if "indeed" in sites:
        print("Recherche sur Indeed (dans ton navigateur)…")
        pw, contexte = ouvrir(cfg)
        try:
            page = contexte.new_page()
            offres = indeed.chercher(page, cfg, suivi.connue, _demander)
            retenues += _evaluer_et_stocker(offres, cfg, suivi, lambda o: indeed.completer(page, o, _demander))
        except Exception as erreur:
            print(f"  Indeed a échoué : {erreur}")
        finally:
            fermer(pw, contexte)
    retenues.sort(key=lambda paire: -paire[1].score)
    print(f"\n{len(retenues)} nouvelle(s) offre(s) retenue(s) :")
    for offre, evaluation in retenues:
        print(f"  [{evaluation.score:3d}] {offre.titre} | {offre.entreprise} | {offre.lieu} | {offre.salaire or 'salaire ?'}")
        print(f"        {offre.url}")
        print(f"        {evaluation.resume}")
    suivi.exporter_csv(cfg["_dossier"] / "offres.csv")
    print("\nTableau complet : offres.csv")
    return 0


def commande_connexion(cfg, suivi, args) -> int:
    pw, contexte = ouvrir(cfg)
    try:
        for adresse in ("https://www.hellowork.com/fr-fr/candidat/connexion-inscription.html", "https://secure.indeed.com/auth"):
            contexte.new_page().goto(adresse, wait_until="domcontentloaded")
        _demander("Connecte-toi à HelloWork et à Indeed dans les onglets ouverts, puis appuie sur Entrée ici.")
    finally:
        fermer(pw, contexte)
    print("Sessions enregistrées dans le profil du navigateur.")
    return 0


def commande_postuler(cfg, suivi, args) -> int:
    if args.mode:
        cfg["candidature"]["mode"] = args.mode
    reglages = cfg["candidature"]
    cv = verifier_candidat(cfg)
    sites = args.site or cfg["recherche"]["sites"]
    limite = args.max or reglages["max_par_session"]
    offres = suivi.a_postuler(cfg["preferences"]["score_minimum"], limite, sites)
    if not offres:
        print("Aucune offre en attente. Lance d'abord « chercher ».")
        return 0
    print(f"{len(offres)} offre(s) à traiter, mode {reglages['mode']}.")
    modules = {"hellowork": hellowork, "indeed": indeed}
    pw, contexte = ouvrir(cfg)
    try:
        page = contexte.new_page()
        for rang, offre in enumerate(offres, 1):
            print(f"\n[{rang}/{len(offres)}] ({offre['score']}) {offre['titre']} | {offre['entreprise']} | {offre['salaire'] or 'salaire ?'}")
            print(f"   {offre['url']}")
            try:
                statut, note = modules[offre["site"]].postuler(page, offre, cfg, cv, _demander)
            except Exception as erreur:
                statut, note = "erreur", str(erreur).splitlines()[0][:200]
            if statut == "non_connecte":
                print(f"   => arrêt : {note}")
                break
            print(f"   => {LIBELLES.get(statut, statut)} : {note}")
            if statut != "nouvelle":
                suivi.changer_statut(offre["cle"], statut, note)
            if statut == "envoyee" and rang < len(offres):
                time.sleep(random.uniform(reglages["pause_min_s"], reglages["pause_max_s"]))
    finally:
        fermer(pw, contexte)
        suivi.exporter_csv(cfg["_dossier"] / "offres.csv")
    return 0


def commande_bilan(cfg, suivi, args) -> int:
    lignes = suivi.toutes()
    compte = Counter(ligne["statut"] for ligne in lignes)
    print(f"{len(lignes)} offre(s) suivie(s) :")
    for statut, nombre in compte.most_common():
        print(f"  {nombre:4d}  {LIBELLES.get(statut, statut)}")
    a_faire = [l for l in lignes if l["statut"] in ("externe", "a_completer", "a_verifier")]
    if a_faire:
        print("\nÀ traiter à la main :")
        for ligne in a_faire:
            print(f"  [{ligne['score']:3d}] {ligne['titre']} | {ligne['entreprise']} | {LIBELLES[ligne['statut']]}\n        {ligne['url']}")
    suivi.exporter_csv(cfg["_dossier"] / "offres.csv")
    return 0


def main(argv=None) -> int:
    analyseur = argparse.ArgumentParser(prog="jobbot", description="Recherche d'offres et aide à la candidature.")
    analyseur.add_argument("--config", default="config.toml", help="fichier de configuration (défaut : config.toml)")
    sous = analyseur.add_subparsers(dest="commande", required=True)
    for nom, aide in (("chercher", "cherche les offres et les note"), ("connexion", "ouvre le navigateur pour te connecter aux sites"),
                      ("postuler", "postule aux offres retenues"), ("bilan", "résume le suivi des candidatures")):
        sous_commande = sous.add_parser(nom, help=aide)
        if nom in ("chercher", "postuler"):
            sous_commande.add_argument("--site", action="append", choices=["hellowork", "indeed"], help="limiter à un site")
        if nom == "postuler":
            sous_commande.add_argument("--mode", choices=["simulation", "confirmation", "auto"], help="remplace candidature.mode")
            sous_commande.add_argument("--max", type=int, help="nombre maximum de candidatures")
    args = analyseur.parse_args(argv)
    try:
        cfg = charger(args.config)
        suivi = Suivi(Path(cfg["_dossier"]) / "candidatures.db")
        commandes = {"chercher": commande_chercher, "connexion": commande_connexion,
                     "postuler": commande_postuler, "bilan": commande_bilan}
        return commandes[args.commande](cfg, suivi, args)
    except ErreurConfig as erreur:
        print(f"Configuration : {erreur}", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print("\nArrêt demandé.")
        return 130
