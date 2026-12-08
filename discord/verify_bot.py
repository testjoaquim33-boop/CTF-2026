#!/usr/bin/env python3
"""
Bot de vérification : poste dans #règles un message avec un bouton
« ✅ J'accepte les règles » ; un clic donne le rôle "Membre", qui débloque
tout le serveur (les non-vérifiés ne voient que #bienvenue et #règles).

Doit tourner EN PERMANENCE : un bouton Discord ne réagit que si le bot est en
ligne. Si le bot est éteint, le clic affiche "Cette interaction a échoué".

Pré-requis :
  - Developer Portal -> onglet Bot -> activer "Server Members Intent".
  - pip install -U discord.py
  - DISCORD_TOKEN="<token du bot>" python3 verify_bot.py
Le message avec le bouton n'est posté qu'une fois (il est épinglé et
reconnu au redémarrage). Pour le reposter, supprime-le dans Discord.
"""
import os
import sys

try:
    import discord
except ImportError:
    sys.exit("Installe d'abord discord.py :  pip install -U discord.py")

ROLE_NAME = "Membre"
RULES_CHANNEL = "règles"
BUTTON_ID = "robrun:verify"
RULES_TEXT = (
    "# 📜 Règles du serveur RobRun\n\n"
    "1. **Respect** : pas d'insultes, de harcèlement ni de discrimination.\n"
    "2. **Pas de spam** ni de pub sans l'accord d'un Admin.\n"
    "3. **Pas de triche** en partie, et pas de pseudo ou d'avatar inapproprié.\n"
    "4. **Les vocaux ont une taille** : Trio = 3, Squad = 6, Raid = 12. Respectez-la.\n"
    "5. **Seuls les rôles Admin et Cheat** peuvent déplacer des joueurs entre vocaux.\n"
    "6. **Les décisions du staff** se discutent en privé, pas en public.\n\n"
    "Clique sur le bouton ci-dessous pour accepter les règles et accéder au serveur. 👇"
)

TOKEN = os.environ.get("DISCORD_TOKEN", "").strip()
if not TOKEN:
    sys.exit("Définis la variable d'environnement DISCORD_TOKEN.")

intents = discord.Intents.default()
intents.members = True
client = discord.Client(intents=intents)


class VerifyView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)  # bouton persistant

    @discord.ui.button(label="✅ J'accepte les règles", style=discord.ButtonStyle.success, custom_id=BUTTON_ID)
    async def verify(self, interaction: discord.Interaction, _button: discord.ui.Button):
        role = discord.utils.get(interaction.guild.roles, name=ROLE_NAME)
        if role is None:
            await interaction.response.send_message("Rôle Membre introuvable, préviens un Admin.", ephemeral=True)
            return
        if role in interaction.user.roles:
            await interaction.response.send_message("Tu es déjà vérifié(e) ✅", ephemeral=True)
            return
        await interaction.user.add_roles(role, reason="Vérification par bouton")
        await interaction.response.send_message(
            f"Bienvenue sur **{interaction.guild.name}** ! Tu as maintenant accès à tout le serveur. 🎮",
            ephemeral=True)
        print(f"[{interaction.guild.name}] {ROLE_NAME} donné à {interaction.user}")


async def ensure_rules_message(guild: discord.Guild):
    channel = discord.utils.get(guild.text_channels, name=RULES_CHANNEL)
    if channel is None:
        print(f"  [{guild.name}] salon #{RULES_CHANNEL} introuvable, lance setup_robrun_server.py")
        return
    for msg in await channel.pins():
        if msg.author == client.user and any(
                getattr(c, "custom_id", None) == BUTTON_ID for row in msg.components for c in row.children):
            print(f"  [{guild.name}] message de vérification déjà en place")
            return
    msg = await channel.send(RULES_TEXT, view=VerifyView())
    await msg.pin()
    print(f"  [{guild.name}] message de vérification posté dans #{RULES_CHANNEL}")


@client.event
async def on_ready():
    client.add_view(VerifyView())  # réactive le bouton après un redémarrage
    print(f"Connecté : {client.user}")
    for guild in client.guilds:
        await ensure_rules_message(guild)


client.run(TOKEN)
