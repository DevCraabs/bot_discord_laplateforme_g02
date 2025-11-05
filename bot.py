import discord
import os
from dotenv import load_dotenv
from discord.ext import commands

# autorisation du bot (intents)
intents = discord.Intents.default()
intents.message_content = True

# chargement du dot.env et interpretation
load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

# definitions du prefix des commandes
bot = commands.Bot(command_prefix="!", intents=intents)

# quand le bot est connecté
@bot.event
async def on_ready():
    await bot.change_presence(activity=discord.Game(name="En mode dev 😎"))
    print(f"✅ Connecté en tant que {bot.user}")

# LISTES DES COMMANDES

@bot.command(name="commandes", help="Affiche la liste des commandes disponibles")
async def commandes(ctx):
    commands_list = [
        ("!ping", "Teste la réactivité du bot"),
        ("!commandes", "Affiche cette liste"),
    ]

    # Formatage du message
    response = "**📜 Liste des commandes disponibles :**\n"
    for name, desc in commands_list:
        response += f"👉 **{name}** — {desc}\n"

    await ctx.send(response)


@bot.command()
async def ping(ctx):
    await ctx.send("pong 🏓")
    
bot.run(TOKEN)
