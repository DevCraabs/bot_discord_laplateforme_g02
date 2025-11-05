import requests
from bs4 import BeautifulSoup
import json
from pathlib import Path

# On stock le chemin relatif du json qui contient les urls dans la variable path
path = "./data/scrapper_sources.json"

# on ouvre le json en stock le contenu dans la variable sources
with open(path, "r", encoding="utf-8") as f:
    sources = json.load(f)

#--------------------------------------------------------------
# on affiche chaque url ranger par theme (key/values)
#for key, values in sources.items():
#    print(f"🔹 {key}")
#    for url in values:
#        print(" ", url)
#--------------------------------------------------------------   

url = sources
# on initie articles_data comme un array vide pour stocker les datas
articles_data = []

#la fonction qui va scrap les articles et les retourner en dico
def get_articles():
    
    for url in sources["web"]:
        print("Début du scrapping sur:", url)
        # on crée la requete http
        res = requests.get(url)
        # on recupere le html brut via la lib BeautifulSoup, et on  stock le resultat dans data
        data = BeautifulSoup(res.text, "html.parser")
        print("page récupérée:", data.title.text)
        # On selection toutes les balise html h2 et a prensentes sur    la page, puis on affiche le nombre d'articles trouvés
        articles = data.select("h2 a")
        print(f" {len(articles)} articles trouvés sur {url}")
        
        # on boucle sur chaque articles trouvé
        for a in articles[:5]:
            # on stock le titre en variable
            title = a.text.strip()
            
            # on stock le liens de l'article
            href = a["href"]
            
            # si l'url ne commence pas par http, on le colle avant la   requete (exemple http://mon site + url de l'article)
            if not href.startswith("http"):
                href = url.strip("/") + href
            
            # on fais une seconde requete sur chaque article pour   récupérer le html brut et on le stock dans page_content
            print("→ Scraping :", href)
            article = requests.get(href)
            page_content = BeautifulSoup(article.text, "html.parser")
            
            #on stock l'article dans content
            content = page_content.find("article")
            
                # Charger la page de l’article
            res_article = requests.get(href, headers=   {"User-Agent":     "Mozilla/5.0"})
            page = BeautifulSoup(res_article.text, "html.parser")
    
            # Sélecteurs adaptés au site
            if "dev.to" in href:
                teaser = page.select_one("div.crayons-article__body     p")
            elif "css-tricks.com" in href:
                teaser = page.select_one("article p")
            elif "smashingmagazine.com" in href:
                teaser = page.select_one("article p")
            else:
                teaser = page.find("p")
    
            # Afficher le résumé
            if teaser:
                content = teaser.text.strip()[:300] if teaser else   "Aucun résumé trouvé."
    
            article_data = {
                "source": url,
                "title": title,
                "url": href,
                "content": content
            }
    
            articles_data.append(article_data)
            
            return articles_data

# 🧾 Résumé final pour debug
for art in articles_data:
    print(f"\n📰 {art['titre']}")
    print(f"🔗 {art['url']}")
    print(f"🧾 {art['resume']}")