# Serveur Discord RobRun — configuration automatique

`setup_robrun_server.py` configure un serveur Discord vide en quelques secondes.

## Ce que le script crée

**Rôles** (du plus haut au plus bas)

| Rôle    | Droits                                                                 |
|---------|------------------------------------------------------------------------|
| Admin   | Administrateur (tout). Attribué automatiquement au propriétaire.       |
| Cheat   | Comme Membre + **déplacer** les membres entre vocaux, mute, deafen.    |
| Membre  | Voir les salons, écrire, rejoindre les vocaux, parler. Pas de "mouv".  |

`@everyone` est aligné sur les droits de Membre (donc jamais de déplacement).

**Salons**

- 📢 INFOS : `#bienvenue` (arrivées des membres, personne n'écrit), `#annonces`, `#règles` (lecture seule, seuls les Admins écrivent)
- 💬 GÉNÉRAL : `#général`, `#recherche-équipe`, `#clips-et-screens`, 🔊 Lobby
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
Une fois terminé, le bot peut être retiré du serveur.
