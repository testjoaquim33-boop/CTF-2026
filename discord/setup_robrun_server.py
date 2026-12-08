#!/usr/bin/env python3
"""
Configure un serveur Discord "RobRun" : rôles + catégories + salons vocaux.

Pré-requis (une seule fois, par le propriétaire du serveur) :
  1. Créer le serveur Discord (vide) depuis l'application Discord.
  2. Aller sur https://discord.com/developers/applications -> New Application
     -> onglet "Bot" -> "Reset Token" (copier le token).
  3. Onglet "OAuth2" -> URL Generator -> cocher scope "bot" et permission
     "Administrator" -> ouvrir l'URL générée et inviter le bot sur le serveur.
  4. Lancer :  DISCORD_TOKEN="<token>" python3 setup_robrun_server.py
     (si le bot est sur plusieurs serveurs : ajouter GUILD_ID="<id>")

Le script est idempotent : relancé, il ne recrée pas ce qui existe déjà
(comparaison par nom) et ne supprime rien.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.request

API = "https://discord.com/api/v10"
TOKEN = os.environ.get("DISCORD_TOKEN", "").strip()
GUILD_ID = os.environ.get("GUILD_ID", "").strip()

# --------------------------------------------------------------------------
# Permissions Discord (bitfield) — https://discord.com/developers/docs/topics/permissions
# --------------------------------------------------------------------------
P = {
    "CREATE_INSTANT_INVITE": 1 << 0,
    "ADMINISTRATOR": 1 << 3,
    "ADD_REACTIONS": 1 << 6,
    "STREAM": 1 << 9,
    "VIEW_CHANNEL": 1 << 10,
    "SEND_MESSAGES": 1 << 11,
    "EMBED_LINKS": 1 << 14,
    "ATTACH_FILES": 1 << 15,
    "READ_MESSAGE_HISTORY": 1 << 16,
    "USE_EXTERNAL_EMOJIS": 1 << 18,
    "CONNECT": 1 << 20,
    "SPEAK": 1 << 21,
    "MUTE_MEMBERS": 1 << 22,
    "DEAFEN_MEMBERS": 1 << 23,
    "MOVE_MEMBERS": 1 << 24,
    "USE_VAD": 1 << 25,
    "CHANGE_NICKNAME": 1 << 26,
    "USE_APPLICATION_COMMANDS": 1 << 31,
    "SEND_MESSAGES_IN_THREADS": 1 << 38,
    "USE_SOUNDBOARD": 1 << 42,
}


def bits(*names):
    v = 0
    for n in names:
        v |= P[n]
    return v


# Permissions de base : voir / écrire / rejoindre / parler, sans déplacer.
BASE_PERMS = bits(
    "CREATE_INSTANT_INVITE", "ADD_REACTIONS", "STREAM", "VIEW_CHANNEL",
    "SEND_MESSAGES", "EMBED_LINKS", "ATTACH_FILES", "READ_MESSAGE_HISTORY",
    "USE_EXTERNAL_EMOJIS", "CONNECT", "SPEAK", "USE_VAD", "CHANGE_NICKNAME",
    "USE_APPLICATION_COMMANDS", "SEND_MESSAGES_IN_THREADS", "USE_SOUNDBOARD",
)
# Vérification par bouton : tant qu'une personne n'a pas cliqué (verify_bot.py),
# elle n'a le rôle Membre et ne voit que #bienvenue et #règles.
VERIFY_GATE = True
EVERYONE_PERMS = 0 if VERIFY_GATE else BASE_PERMS
LOBBY_VIEW = bits("VIEW_CHANNEL", "READ_MESSAGE_HISTORY")

# "Cheat" = base + déplacer les membres entre salons vocaux (+ mute/deafen).
CHEAT_PERMS = BASE_PERMS | bits("MOVE_MEMBERS", "MUTE_MEMBERS", "DEAFEN_MEMBERS")

# --------------------------------------------------------------------------
# Plan du serveur (modifiable)
# --------------------------------------------------------------------------
ROLES = [
    # (nom, permissions, couleur hex, hoist = affiché séparément, mentionnable)
    ("Admin",  bits("ADMINISTRATOR"), 0xE74C3C, True,  True),
    ("Cheat",  CHEAT_PERMS,           0x9B59B6, True,  True),
    ("Membre", BASE_PERMS,            0x3498DB, False, False),
]

AFK_TIMEOUT = 1800  # 30 min d'inactivité en vocal avant déplacement vers 💤 AFK
TRIO_COUNT = 5    # salons vocaux limités à 3
SQUAD_COUNT = 3   # salons vocaux limités à 6
RAID_COUNT = 2    # salons vocaux limités à 12

# Chaque catégorie : nom, liste de salons (type, nom, options), overwrites
CATEGORIES = [
    {
        "name": "📢 INFOS",
        "channels": [
            ("text", "bienvenue", {"topic": "👋 Arrivées sur le serveur — personne ne peut écrire ici",
                                   "system_channel": True, "everyone_allow": LOBBY_VIEW,
                                   "everyone_deny": bits("SEND_MESSAGES", "SEND_MESSAGES_IN_THREADS", "ADD_REACTIONS")}),
            ("text", "règles", {"topic": "Règles du serveur — clique sur le bouton pour accéder au serveur",
                                "everyone_allow": LOBBY_VIEW}),
            ("text", "annonces", {"topic": "Annonces officielles du serveur RobRun"}),
        ],
        # Lecture seule pour tout le monde, écriture pour les Admins.
        "overwrites": {"everyone_deny": bits("SEND_MESSAGES", "SEND_MESSAGES_IN_THREADS", "ADD_REACTIONS"),
                       "allow_roles": {"Admin": bits("SEND_MESSAGES", "ADD_REACTIONS")},
                       # Les bots (Carl-bot...) doivent pouvoir poster le message de vérification.
                       "allow_bots": bits("VIEW_CHANNEL", "SEND_MESSAGES", "ADD_REACTIONS",
                                          "READ_MESSAGE_HISTORY", "EMBED_LINKS")},
    },
    {
        "name": "💬 GÉNÉRAL",
        "channels": [
            ("text", "général", {"topic": "Discussion générale"}),
            ("text", "recherche-équipe", {"topic": "Cherche des coéquipiers pour RobRun (3 / 6 / 12)"}),
            ("text", "clips-et-screens", {"topic": "Vos meilleurs moments RobRun"}),
            ("voice", "🔊 Lobby", {"user_limit": 0}),
            # Salon AFK natif : Discord y déplace les inactifs (muet/sourd, sans parler)
            # au bout de AFK_TIMEOUT secondes. Valeurs possibles : 60, 300, 900, 1800, 3600.
            ("voice", "💤 AFK", {"user_limit": 0, "afk_channel": True}),
        ],
    },
    {
        "name": "🎮 ROBRUN — TRIO (3)",
        "channels": [("voice", f"Trio {i}", {"user_limit": 3}) for i in range(1, TRIO_COUNT + 1)],
    },
    {
        "name": "🎮 ROBRUN — SQUAD (6)",
        "channels": [("voice", f"Squad {i}", {"user_limit": 6}) for i in range(1, SQUAD_COUNT + 1)],
    },
    {
        "name": "🎮 ROBRUN — RAID (12)",
        "channels": [("voice", f"Raid {i}", {"user_limit": 12}) for i in range(1, RAID_COUNT + 1)],
    },
    {
        "name": "🛠️ STAFF",
        "channels": [
            ("text", "staff", {"topic": "Salon réservé aux Admins et Cheat"}),
            ("voice", "🔊 Staff", {"user_limit": 0}),
        ],
        # Invisible pour tout le monde sauf Admin et Cheat.
        "overwrites": {"everyone_deny": bits("VIEW_CHANNEL"),
                       "allow_roles": {"Admin": bits("VIEW_CHANNEL"), "Cheat": bits("VIEW_CHANNEL")}},
    },
]

CHANNEL_TYPE = {"text": 0, "voice": 2, "category": 4}

# --------------------------------------------------------------------------
# Client HTTP minimal avec gestion du rate-limit
# --------------------------------------------------------------------------


def api(method, path, body=None):
    url = API + path
    data = json.dumps(body).encode() if body is not None else None
    for _attempt in range(8):
        req = urllib.request.Request(url, data=data, method=method)
        req.add_header("Authorization", f"Bot {TOKEN}")
        req.add_header("User-Agent", "DiscordBot (robrun-setup, 1.0)")
        if data is not None:
            req.add_header("Content-Type", "application/json")
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = resp.read()
                return json.loads(raw) if raw else None
        except urllib.error.HTTPError as e:
            payload = e.read().decode(errors="replace")
            if e.code == 429:
                try:
                    wait = float(json.loads(payload).get("retry_after", 1.0))
                except Exception:
                    wait = 1.5
                print(f"  ... rate limit, pause {wait:.1f}s")
                time.sleep(wait + 0.2)
                continue
            raise SystemExit(f"Erreur API {e.code} sur {method} {path}: {payload}")
    raise SystemExit("Trop de tentatives (rate limit).")


def log(msg):
    print(msg, flush=True)


# --------------------------------------------------------------------------
# Étapes
# --------------------------------------------------------------------------


def pick_guild():
    if GUILD_ID:
        return GUILD_ID
    guilds = api("GET", "/users/@me/guilds")
    if not guilds:
        raise SystemExit("Le bot n'est sur aucun serveur : invite-le d'abord (OAuth2 -> bot + Administrator).")
    if len(guilds) > 1:
        log("Le bot est sur plusieurs serveurs, précise GUILD_ID parmi :")
        for g in guilds:
            log(f"  {g['id']}  {g['name']}")
        raise SystemExit(1)
    return guilds[0]["id"]


def ensure_roles(gid, existing_roles):
    by_name = {r["name"]: r for r in existing_roles}
    roles = {}
    for name, perms, color, hoist, mentionable in ROLES:
        body = {"name": name, "permissions": str(perms), "color": color,
                "hoist": hoist, "mentionable": mentionable}
        if name in by_name:
            roles[name] = api("PATCH", f"/guilds/{gid}/roles/{by_name[name]['id']}", body)
            log(f"[rôle] {name:7} mis à jour")
        else:
            roles[name] = api("POST", f"/guilds/{gid}/roles", body)
            log(f"[rôle] {name:7} créé")
    # Hiérarchie : [rôle du bot] > Admin > Cheat > Membre > @everyone.
    # Le rôle du bot doit rester tout en haut (il est inclus dans la requête,
    # sinon Discord répond "Missing Permissions").
    me = api("GET", "/users/@me")
    member = api("GET", f"/guilds/{gid}/members/{me['id']}")
    all_roles = [r for r in api("GET", f"/guilds/{gid}/roles") if r["id"] != gid]
    bot_roles = [r for r in all_roles if r["id"] in member["roles"]]
    ordered_ids = [r["id"] for r in sorted(bot_roles, key=lambda r: -r["position"])]
    ordered_ids += [roles[name]["id"] for name, *_rest in ROLES if name != "Membre"]
    # Les rôles des autres bots (Carl-bot...) sont placés au-dessus de Membre
    # pour qu'ils puissent le donner (vérification, auto-rôle).
    ordered_ids += [r["id"] for r in all_roles if r["managed"] and r["id"] not in ordered_ids]
    ordered_ids.append(roles["Membre"]["id"])
    n = len(ordered_ids)
    positions = [{"id": rid, "position": n - i} for i, rid in enumerate(ordered_ids)]
    try:
        api("PATCH", f"/guilds/{gid}/roles", positions)
        log("[rôle] hiérarchie Admin > Cheat > Membre appliquée")
    except SystemExit as e:
        log(f"[rôle] ⚠ impossible de réordonner automatiquement ({e}) ; à faire à la main dans Paramètres > Rôles")
    return roles


def restrict_everyone(gid):
    api("PATCH", f"/guilds/{gid}/roles/{gid}", {"permissions": str(EVERYONE_PERMS)})
    log("[rôle] @everyone : " + ("aucun accès tant que non vérifié (bouton)" if VERIFY_GATE else "permissions de base"))


def build_overwrites(gid, roles, spec):
    if not spec:
        return []
    ows = [{"id": gid, "type": 0, "allow": "0", "deny": str(spec.get("everyone_deny", 0))}]
    for rname, allow in spec.get("allow_roles", {}).items():
        ows.append({"id": roles[rname]["id"], "type": 0, "allow": str(allow), "deny": "0"})
    if spec.get("allow_bots"):
        for r in api("GET", f"/guilds/{gid}/roles"):
            if r["managed"] and r["id"] != gid:
                ows.append({"id": r["id"], "type": 0, "allow": str(spec["allow_bots"]), "deny": "0"})
    return ows


def ensure_channels(gid, roles):
    existing = api("GET", f"/guilds/{gid}/channels")
    cats = {c["name"]: c for c in existing if c["type"] == 4}
    chans = {(c.get("parent_id"), c["name"]): c for c in existing if c["type"] != 4}

    # Salons créés par défaut par Discord sur un serveur neuf : on les réutilise
    # (déplacés dans la bonne catégorie) au lieu de créer des doublons.
    adopt = {(0, "général"): "général", (2, "Général"): "🔊 Lobby"}
    adopted = {}
    for c in existing:
        if c["type"] == 4:
            continue
        target = adopt.get((c["type"], c["name"]))
        if target and c.get("parent_id") not in {v["id"] for v in cats.values() if v["name"] in {x["name"] for x in CATEGORIES}}:
            adopted[target] = c

    for pos, cat in enumerate(CATEGORIES):
        ows = build_overwrites(gid, roles, cat.get("overwrites"))
        if cat["name"] in cats:
            category = cats[cat["name"]]
            api("PATCH", f"/channels/{category['id']}", {"position": pos, "permission_overwrites": ows})
            log(f"[catégorie] {cat['name']} existante")
        else:
            category = api("POST", f"/guilds/{gid}/channels",
                           {"name": cat["name"], "type": 4, "position": pos, "permission_overwrites": ows})
            log(f"[catégorie] {cat['name']} créée")

        for kind, name, opts in cat["channels"]:
            key = (category["id"], name)
            body = {"name": name, "type": CHANNEL_TYPE[kind], "parent_id": category["id"],
                    "permission_overwrites": ows}
            if kind == "voice":
                body["user_limit"] = opts.get("user_limit", 0)
            else:
                body["topic"] = opts.get("topic", "")
            if "everyone_deny" in opts or "everyone_allow" in opts:
                # Overwrite @everyone propre au salon, fusionné avec ceux de la catégorie.
                merged = [o for o in ows if o["id"] != gid]
                cat_ow = next((o for o in ows if o["id"] == gid), {"allow": "0", "deny": "0"})
                allow = int(cat_ow["allow"]) | opts.get("everyone_allow", 0)
                deny = (int(cat_ow["deny"]) | opts.get("everyone_deny", 0)) & ~allow
                merged.append({"id": gid, "type": 0, "allow": str(allow), "deny": str(deny)})
                body["permission_overwrites"] = merged
            if key in chans:
                created = api("PATCH", f"/channels/{chans[key]['id']}", body)
                log(f"    [{kind}] {name} mis à jour")
            elif name in adopted:
                created = api("PATCH", f"/channels/{adopted[name]['id']}", body)
                log(f"    [{kind}] {name} récupéré depuis le salon par défaut « {adopted[name]['name']} »")
            else:
                created = api("POST", f"/guilds/{gid}/channels", body)
                log(f"    [{kind}] {name} créé" + (f" (limite {body['user_limit']})" if kind == "voice" and body["user_limit"] else ""))
            if opts.get("afk_channel"):
                api("PATCH", f"/guilds/{gid}", {"afk_channel_id": created["id"], "afk_timeout": AFK_TIMEOUT})
                log(f"    [{kind}] {name} défini comme salon AFK ({AFK_TIMEOUT // 60} min d'inactivité)")
            if opts.get("system_channel"):
                # Discord y poste les messages d'arrivée des nouveaux membres.
                api("PATCH", f"/guilds/{gid}", {"system_channel_id": created["id"], "system_channel_flags": 0})
                log(f"    [{kind}] {name} défini comme salon d'arrivée (salon système)")

    # Catégories par défaut de Discord devenues vides -> supprimées.
    refreshed = api("GET", f"/guilds/{gid}/channels")
    for c in refreshed:
        if c["type"] == 4 and c["name"] in ("Salons textuels", "Salons vocaux", "Text Channels", "Voice Channels"):
            if not any(x.get("parent_id") == c["id"] for x in refreshed):
                api("DELETE", f"/channels/{c['id']}")
                log(f"[catégorie] {c['name']} (vide, par défaut) supprimée")


def give_admin_to_owner(gid, roles):
    guild = api("GET", f"/guilds/{gid}")
    owner_id = guild["owner_id"]
    api("PUT", f"/guilds/{gid}/members/{owner_id}/roles/{roles['Admin']['id']}")
    log(f"[membre] rôle Admin attribué au propriétaire du serveur ({owner_id})")
    return guild


def give_membre_to_everyone(gid, roles):
    """Donne le rôle Membre à tous les humains qui ne l'ont pas encore."""
    rid = roles["Membre"]["id"]
    after, given = "0", 0
    while True:
        try:
            page = api("GET", f"/guilds/{gid}/members?limit=1000&after={after}")
        except SystemExit:
            log("[membre] ⚠ liste des membres inaccessible : active « Server Members Intent » dans "
                "l'onglet Bot du Developer Portal, puis relance le script.")
            return
        if not page:
            break
        for m in page:
            if m["user"].get("bot") or rid in m["roles"]:
                continue
            api("PUT", f"/guilds/{gid}/members/{m['user']['id']}/roles/{rid}")
            given += 1
            log(f"[membre] Membre attribué à {m['user']['username']}")
        after = page[-1]["user"]["id"]
        if len(page) < 1000:
            break
    log(f"[membre] {given} membre(s) ont reçu le rôle Membre")


def main():
    if not TOKEN:
        raise SystemExit("Définis la variable d'environnement DISCORD_TOKEN.")
    me = api("GET", "/users/@me")
    log(f"Connecté en tant que {me['username']} (bot)")
    gid = pick_guild()
    guild = api("GET", f"/guilds/{gid}")
    log(f"Serveur cible : {guild['name']} ({gid})\n")

    existing_roles = api("GET", f"/guilds/{gid}/roles")
    roles = ensure_roles(gid, existing_roles)
    restrict_everyone(gid)
    ensure_channels(gid, roles)
    give_admin_to_owner(gid, roles)
    give_membre_to_everyone(gid, roles)
    log("\nTerminé ✅  Le serveur RobRun est configuré.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(130)
