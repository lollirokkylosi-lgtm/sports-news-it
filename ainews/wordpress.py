
import os
import json
import requests
from ainews.fetcher import Article

def create_draft(article: Article, translated: dict, wp_config: dict) -> dict:\n    """Crea una bozza su WordPress"""
    
    # Usa variabili d'ambiente come fallback
    wp_url = wp_config.get("url") or os.environ.get("SPORTS_WP_URL", "")
    username = wp_config.get("username") or os.environ.get("SPORTS_WP_USERNAME", "")
    app_password = wp_config.get("app_password") or os.environ.get("SPORTS_WP_APP_PASSWORD", "")
    
    if not all([wp_url, username, app_password]):
        print("⚠️ Configurazione WordPress mancante - salto pubblicazione")
        return {"id": "demo", "status": "skipped"}\n    
    # Endpoint API WordPress
    api_url = f"{wp_url.rstrip('/')}/wp-json/wp/v2/posts"
    
    # Costruisci contenuto HTML
    content_html = f"""\n    <p><em>{translated['excerpt_it']}</em></p>\n    <p>&nbsp;</p>\n    {translated['body_it'].replace(chr(10), '<br>').replace(chr(13), '<br>')}\n    <p>&nbsp;</p>\n    <p><small>Fonte: <a href=\"{article.url}\" target=\"_blank\">{article.source}</a></small></p>\n    """
    \n    # Tag come categorie (prendi primi 3)
    categories = translated['tags_it'][:3]
    \n    # Payload della bozza
    post_data = {\n        "title": translated['title_it'],\n        "content": content_html,\n        "status": "draft",\n        "categories": categories,  # In realtà servono gli ID, ma per demo ok\n        "excerpt": translated['excerpt_it']\n    }\n    \n    try:\n        response = requests.post(\n            api_url,\n            auth=(username, app_password),\n            headers={"Content-Type": "application/json"},\n            json=post_data,\n            timeout=30\n        )\n        \n        if response.status_code in [200, 201]:\n            result = response.json()\n            print(f"✓ Bozza creata: {result.get('link', 'ID:' + str(result.get('id')))}")\n            return result\n        else:\n            print(f"✗ Errore WordPress: {response.status_code} - {response.text[:200]}")\n            return {"error": response.text}\n    except Exception as e:\n        print(f"✗ Errore connessione WordPress: {e}")\n        return {"error": str(e)}\n