import os, requests
from dotenv import load_dotenv
load_dotenv()


API_URL = "https://router.huggingface.co/hf-inference/models/facebook/mbart-large-50-many-to-many-mmt"



headers = {"Authorization": f"Bearer {os.getenv('HF_TOKEN')}"}
data = {}

def summarize_text(text: str) -> str:
    """
    Envoie un texte à HuggingFace et renvoie le résumé en français.
    """
    headers = {"Authorization": f"Bearer {os.getenv('HF_TOKEN')}"}

    # Le prompt qu'on envoie au modèle
    payload = {
    "inputs": f"Summarize the following text in French: {text[:2000]}",
    "parameters": {
        "src_lang": "en_XX",
        "tgt_lang": "fr_XX"
    }
}

    # Envoi de la requête à Hugging Face
    response = requests.post(API_URL, headers=headers, json=payload)

    # Vérification du statut de la réponse
    if response.status_code != 200:
        print("⚠️ Erreur HuggingFace:", response.text)
        return "Erreur lors du résumé"

    # Extraction du texte du résumé
    data = response.json()
    return data[0]["translation_text"]


if __name__ == "__main__":
    texte = """
    React is a JavaScript library developed by Facebook.  
It allows developers to create dynamic and high-performance user interfaces through a system of reusable components.  
Used by millions of developers, it makes building modern web    applications easier.

    """
    print(summarize_text(texte))
