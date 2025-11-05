import discord
import os
from dotenv import load_dotenv
from discord.ext import commands
from scrapper.response import format_summary_for_discord
from scrapper.sender import check_for_news, send_daily_news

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
    print(f"✅ Connecté en tant que {bot.user}")
    if not check_for_news.is_running():
        check_for_news.start(bot)  # 👈 On passe le bot ici
        print("🕒 Boucle d'envoi de news démarrée.")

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
    
@bot.command(name="article")
async def send_article_summary(ctx, *, content: str):
    response = format_summary_for_discord("Titre d'exemple", content)
    await ctx.send(response)
    
@bot.command(name="news")
async def news(ctx):
    """
    Commande manuelle pour envoyer les news du jour.
    """
    await ctx.send("📰 Récupération des dernières actualités...")

    try:
        channel_id = ctx.channel.id  # On poste dans le salon d'où vient la commande
        await send_daily_news(bot, channel_id)
        await ctx.send("✅ News envoyées avec succès !")
    except Exception as e:
        await ctx.send(f"❌ Erreur pendant l'envoi des news : {e}")
        print("Erreur dans !news :", e)
    
bot.run(TOKEN)
