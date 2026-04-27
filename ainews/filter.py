
from ainews.fetcher import Article
from ainews.storage import is_seen
import re

def score_article(article: Article, config: dict) -> float:
    """Calcola il punteggio di rilevanza per sport"""
    text = (article.title + " " + article.summary).lower()
    score = 0.5  # base

    # Boost per keyword sportive
    boost_keywords = [k.lower() for k in config.get("keywords_boost", [])]
    exclude_keywords = [k.lower() for k in config.get("keywords_exclude", [])]

    # Escludi se contiene keyword escluse
    for kw in exclude_keywords:
        if kw in text:
            return 0.0

    # Boost per keyword importanti
    for kw in boost_keywords:
        if kw in text:
            score += 0.15

    # Penalizza titoli troppo corti
    if len(article.title) < 20:
        score -= 0.2

    # Penalizza articoli molto vecchi (solo sommario, no testo)
    if len(article.summary) < 30:
        score -= 0.3

    # Bonus per squadre/calciatori famosi
    top_keywords = ["serie a", "serie b", "champions", "mondiale", "coppa italia", 
                    "juventus", "inter", "milan", "napoli", "roma", "lazio", "atalanta",
                    "basket", "legabasket", "nba", "eurolega", "virtus", "olimpia"]
    for kw in top_keywords:
        if kw in text:
            score += 0.05

    return min(score, 1.0)

def filter_articles(articles: list[Article], config: dict) -> list[Article]:
    """Filtra articoli duplicati e calcola score"""
    min_score = config.get("min_relevance_score", 0.5)
    results = []
    seen_urls = set()

    for art in articles:
        # Skip già processati
        if is_seen(art.url):
            continue
        
        # Skip URL duplicate
        if art.url in seen_urls:
            continue
        seen_urls.add(art.url)

        art.relevance_score = score_article(art, config)
        if art.relevance_score >= min_score:
            results.append(art)

    # Ordina per score decrescente
    results.sort(key=lambda x: x.relevance_score, reverse=True)
    return results
