
import os
import json
from openai import OpenAI
from ainews.fetcher import Article

def translate_article(article: Article, style_prompt: str, model: str = "gpt-4o") -> dict:
    """
    Traduce e formatta un articolo sportivo in italiano.
    
    Returns dict con: title_it, body_it, excerpt_it, tags_it
    """
    client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

    source_text = f"""
TITOLO ORIGINALE: {article.title}
FONTE: {article.source}
URL: {article.url}

CONTENUTO:
{article.summary}
{article.full_text[:2000] if article.full_text else ''}
""".strip()

    # Prompt ottimizzato per sport (calcio/basket)
    system = """Sei un esperto giornalista sportivo italiano. 
Scrivi articoli sportivi coinvolgenti, precisi e professionali.
Mantieni i toni del giornalismo sportivo italiano (né troppo formali, né troppo gergali).
Se mancano informazioni nel testo, non inventare dettagli."""

    user_prompt = f"""Traduci e adatta in italiano questo articolo sportivo.

{source_text}

Rispondi SOLO con questo JSON (nessun testo extra):
{{
  "titolo": "Titolo in italiano (max 80 caratteri, effetto clickbait sportivo)",
  "corpo": "Testo in italiano (3-4 paragrafi, 250-400 parole). Usa terminologia sportiva corretta.",
  "excerpt": "Sottotitolo/riassunto (max 160 caratteri)",
  "tags": ["calcio", "serie-a"] o ["basket", "legabasket"] ecc.
}}

Note:
- Mantieni nomi propri (calciatori, allenatori) in italiano
- Traduci termini tecnici ma mantieni il sapore sportivo
- Usa congiuntivi e modi corretti"""

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user_prompt},
        ],
        response_format={"type": "json_object"},
        temperature=0.5,
    )

    result = json.loads(response.choices[0].message.content)
    return {
        "title_it": result.get("titolo", article.title),
        "body_it": result.get("corpo", ""),
        "excerpt_it": result.get("excerpt", ""),
        "tags_it": result.get("tags", []),
    }
