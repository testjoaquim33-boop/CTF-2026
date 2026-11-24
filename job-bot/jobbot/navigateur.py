"""Ouverture du navigateur avec un profil conservé (tes sessions restent ouvertes)."""
from __future__ import annotations

import os
import re
from pathlib import Path

BLOCAGE = re.compile(r"security check|just a moment|un instant|vérification|verify you are human|captcha", re.I)


def ouvrir(cfg: dict):
    """Renvoie (playwright, contexte). À fermer avec fermer()."""
    try:
        from playwright.sync_api import Error, sync_playwright
    except ImportError as erreur:
        raise SystemExit("Playwright manque : lance « pip install -r requirements.txt ».") from erreur

    reglages = cfg["navigateur"]
    profil = Path(reglages["profil"])
    if not profil.is_absolute():
        profil = cfg["_dossier"] / profil
    options = {
        "user_data_dir": str(profil),
        "headless": os.environ.get("JOBBOT_SANS_FENETRE") == "1",
        "locale": "fr-FR",
        "viewport": {"width": 1280, "height": 900},
    }
    if os.environ.get("JOBBOT_PROXY"):
        options["proxy"] = {"server": os.environ["JOBBOT_PROXY"]}
    executable = os.environ.get("JOBBOT_NAVIGATEUR_EXE")
    canal = reglages["canal"]
    pw = sync_playwright().start()
    try:
        if executable:
            contexte = pw.chromium.launch_persistent_context(executable_path=executable, **options)
        elif canal and canal != "chromium":
            try:
                contexte = pw.chromium.launch_persistent_context(channel=canal, **options)
            except Error:
                print(f"  Navigateur « {canal} » introuvable, j'utilise Chromium.")
                contexte = pw.chromium.launch_persistent_context(**options)
        else:
            contexte = pw.chromium.launch_persistent_context(**options)
    except Error as erreur:
        pw.stop()
        raise SystemExit(f"Impossible d'ouvrir le navigateur : {erreur}\nEssaie « playwright install chromium ».")
    return pw, contexte


def fermer(pw, contexte) -> None:
    try:
        contexte.close()
    finally:
        pw.stop()


def attendre_si_bloque(page, demander) -> None:
    """Si le site affiche un contrôle anti-robot, te laisse le résoudre à la main."""
    try:
        titre = page.title()
    except Exception:
        return
    if BLOCAGE.search(titre):
        demander("   Le site affiche un contrôle de sécurité. Résous-le dans le navigateur puis appuie sur Entrée.")
