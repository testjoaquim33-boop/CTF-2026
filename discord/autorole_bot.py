#!/usr/bin/env python3
"""
Bot d'auto-rôle : donne le rôle "Membre" à chaque personne qui rejoint le serveur.

Doit tourner EN PERMANENCE (PC allumé, Raspberry Pi, petit VPS...) : s'il est
éteint au moment d'une arrivée, le rôle n'est pas donné (relancer
setup_robrun_server.py rattrape alors les oubliés).

Pré-requis :
  - Developer Portal -> ton application -> onglet Bot -> activer
    "Server Members Intent" (sinon le bot ne voit pas les arrivées).
  - pip install -U discord.py
  - DISCORD_TOKEN="<token du bot>" python3 autorole_bot.py
"""
import os
import sys

try:
    import discord
except ImportError:
    sys.exit("Installe d'abord discord.py :  pip install -U discord.py")

ROLE_NAME = "Membre"
TOKEN = os.environ.get("DISCORD_TOKEN", "").strip()
if not TOKEN:
    sys.exit("Définis la variable d'environnement DISCORD_TOKEN.")

intents = discord.Intents.default()
intents.members = True  # nécessite "Server Members Intent" côté Developer Portal
client = discord.Client(intents=intents)


@client.event
async def on_ready():
    print(f"Connecté : {client.user} — en attente des arrivées sur {len(client.guilds)} serveur(s).")
    # Rattrapage au démarrage : tous les humains sans le rôle le reçoivent.
    for guild in client.guilds:
        role = discord.utils.get(guild.roles, name=ROLE_NAME)
        if not role:
            print(f"  [{guild.name}] rôle {ROLE_NAME} introuvable, lance setup_robrun_server.py")
            continue
        async for member in guild.fetch_members(limit=None):
            if not member.bot and role not in member.roles:
                await member.add_roles(role, reason="Auto-rôle au démarrage")
                print(f"  [{guild.name}] {ROLE_NAME} donné à {member}")


@client.event
async def on_member_join(member: discord.Member):
    if member.bot:
        return
    role = discord.utils.get(member.guild.roles, name=ROLE_NAME)
    if role:
        await member.add_roles(role, reason="Auto-rôle à l'arrivée")
        print(f"[{member.guild.name}] {ROLE_NAME} donné à {member}")


client.run(TOKEN)
