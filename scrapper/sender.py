import asyncio
from scrapper.scrapper import get_articles
from scrapper.llm import summarize_text
from scrapper.response import format_summary_for_discord
from datetime import datetime, time, timezone
from discord.ext import tasks
import os
from dotenv import load_dotenv

load_dotenv()

last_sent_date = None


async def send_daily_news(bot, channel_id):
    """Envoie les news du jour."""
    channel = bot.get_channel(channel_id)

    if not channel:
        print(f"⚠️ Impossible de trouver le salon {channel_id}")
        return

    articles = get_articles()
    if not articles:
        await channel.send("⚠️ Aucun article trouvé aujourd’hui.")
        return

    for article in articles[:3]:
        title = article["title"]
        url = article["url"]
        content = article["content"]

        summary = summarize_text(content)
        message = format_summary_for_discord(title, url, summary)
        await channel.send(message)

    print(f"✅ {len(articles)} articles envoyés sur Discord.")


@tasks.loop(minutes=1)
async def check_for_news(bot):
    """Boucle qui vérifie toutes les minutes si c’est l’heure d’envoyer les news."""
    global last_sent_date

    now = datetime.now(timezone.utc).astimezone()
    target_time = time(9, 0)

    if (
        now.hour == target_time.hour
        and now.minute == target_time.minute
        and (last_sent_date is None or last_sent_date != now.date())
    ):
        channel_id = int(os.getenv("NEWS_CHANNEL_ID"))
        await send_daily_news(bot, channel_id)
        last_sent_date = now.date()
        print(f"📰 News envoyées le {last_sent_date} à 9h00 !")
