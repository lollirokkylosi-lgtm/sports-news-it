
import feedparser
import requests
from datetime import datetime, timedelta
from typing import List
from ainews.storage import get_db

class Article:
    def __init__(self, title: str, url: str, source: str, published, summary: str = ""):
        self.title = title
        self.url = url
        self.source = source
        self.published = published
        self.summary = summary
        self.relevance_score = 0.0
        self.full_text = ""

def fetch_source(source: dict, max_age_hours: int = 48) -> List[Article]:
    """Scarica articoli da una fonte RSS"""
    articles = []
    try:
        feed = feedparser.parse(source["url"])
        max_age = datetime.utcnow() - timedelta(hours=max_age_hours)
        
        for entry in feed.entries[:30]:
            # Data pubblicazione
            if hasattr(entry, 'published_parsed'):
                pub_time = datetime(*entry.published_parsed[:6])
            else:
                pub_time = datetime.utcnow()
            
            if pub_time < max_age:
                continue
            
            title = entry.get('title', 'No title')
            url = entry.get('link', '')
            summary = entry.get('summary', '')
            
            # Pulizia sommario
            if summary:
                # Rimuovi tag HTML
                import re
                summary = re.sub('<[^<]+?>', '', summary)
                summary = summary[:500]
            
            articles.append(Article(title, url, source["name"], pub_time, summary))
    except Exception as e:
        print(f"Errore nel fetch di {source['name']}: {e}")
    
    return articles

def fetch_full_text(url: str) -> str:
    """Scarica testo completo (placeholder - implementare se serve)"""
    try:
        resp = requests.get(url, timeout=10, headers={'User-Agent': 'Mozilla/5.0'})
        # Estrai testo pulito (semplificato)
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(resp.content, 'html.parser')
        # Rimuovi script/style
        for script in soup(["script", "style"]):
            script.decompose()
        text = soup.get_text(separator=' ', strip=True)
        # Limita lunghezza
        return text[:3000]
    except:
        return ""
