# Serveur Discord RobRun — configuration automatique

`setup_robrun_server.py` configure un serveur Discord vide en quelques secondes.

## Ce que le script crée

**Rôles** (du plus haut au plus bas)

| Rôle    | Droits                                                                 |
|---------|------------------------------------------------------------------------|
| Admin   | Administrateur (tout). Attribué automatiquement au propriétaire.       |
| Cheat   | Comme Membre + **déplacer** les membres entre vocaux, mute, deafen.    |
| Membre  | Voir les salons, écrire, rejoindre les vocaux, parler. Pas de "mouv".  |

`@everyone` (non vérifié) ne voit que `#bienvenue` et `#règles`, en lecture seule.
Le rôle Membre, obtenu en cliquant sur le bouton de vérification, débloque le reste
(`VERIFY_GATE = False` dans le script pour revenir à un serveur ouvert).

**Salons**

- 📢 INFOS : `#bienvenue` (arrivées des membres, personne n'écrit), `#annonces`, `#règles` (lecture seule, seuls les Admins écrivent)
- 💬 GÉNÉRAL : `#général`, `#recherche-équipe`, `#clips-et-screens`, 🔊 Lobby, 💤 AFK (salon AFK natif, 30 min d'inactivité)
- 🎮 ROBRUN — TRIO (3) : Trio 1 → 5 (vocaux limités à 3)
- 🎮 ROBRUN — SQUAD (6) : Squad 1 → 3 (vocaux limités à 6)
- 🎮 ROBRUN — RAID (12) : Raid 1 → 2 (vocaux limités à 12)
- 🛠️ STAFF : `#staff` + 🔊 Staff (visibles uniquement par Admin et Cheat)

Les quantités se règlent en haut du script (`TRIO_COUNT`, `SQUAD_COUNT`, `RAID_COUNT`).

## Utilisation

1. Créer un serveur vide dans Discord.
2. Sur <https://discord.com/developers/applications> : **New Application** → onglet **Bot** → **Reset Token** (copier le token).
3. Onglet **OAuth2** → *URL Generator* → scope `bot` + permission **Administrator** → ouvrir l'URL et inviter le bot sur le serveur.
4. Lancer :

```bash
DISCORD_TOKEN="le_token" python3 discord/setup_robrun_server.py
```

Si le bot est présent sur plusieurs serveurs, ajouter `GUILD_ID="..."`.

Le script est idempotent : on peut le relancer, il met à jour sans dupliquer ni supprimer.
Le script donne aussi le rôle Membre à tous les humains déjà présents
(nécessite « Server Members Intent » activé dans l'onglet Bot du Developer Portal).

## Vérification par bouton (rôle Membre)

Un bouton Discord ne réagit que si un bot est en ligne. Deux options :

- **Bot public gratuit (recommandé)** : Carl-bot, type de reaction role « verify »,
  rôle `Membre`, posté dans `#règles`. Le rôle de Carl-bot doit être placé
  au-dessus de `Membre` dans Paramètres → Rôles.
- **Bot maison** : `verify_bot.py` poste les règles + un bouton
  « ✅ J'accepte les règles » dans `#règles` et donne `Membre` au clic.
  À faire tourner sur une machine toujours allumée (Server Members Intent activé) :

```bash
pip install -U discord.py
DISCORD_TOKEN="le_token" python3 discord/verify_bot.py
```

## Rôle Membre automatique à l'arrivée (sans vérification)

Discord ne le fait pas nativement : il faut un bot allumé en permanence.

- **Option simple** : un bot public gratuit avec une fonction « Autorole »
  (Dyno, Carl-bot, MEE6...) configuré pour donner `Membre` à l'arrivée.
- **Option maison** : `autorole_bot.py` (voir l'en-tête du fichier), à faire
  tourner sur une machine toujours allumée :

```bash
pip install -U discord.py
DISCORD_TOKEN="le_token" python3 discord/autorole_bot.py
```

Dans les deux cas, relancer `setup_robrun_server.py` rattrape les membres
arrivés pendant que le bot était éteint.
