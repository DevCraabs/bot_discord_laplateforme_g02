# response.py
from scrapper.llm import summarize_text

def format_summary_for_discord(title: str, url: str, content: str) -> str:

    # resultat de llm.py
    summary = summarize_text(content)

    # template du message
    formatted = (
        f"📰 **{title}**\n"
        f"🔗 {url}\n\n"
        f"💬 **Résumé :**\n"
        f"> {summary.strip()}\n"
    )

    # resultat a envoyer
    return formatted
