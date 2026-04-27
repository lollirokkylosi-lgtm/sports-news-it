/usr/bin/env python3
"""
sports-news-it: Sport news aggregator (Calcio & Basket) → Italian → WordPress drafts
"""
import os
import sys
import yaml
import argparse
from dotenv import load_dotenv
from rich.console import Console
from rich.table import Table

from ainews.storage import init_db, get_stats
from ainews.fetcher import fetch_source
from ainews.filter import filter_articles
from ainews.translator import translate_article
from ainews.wordpress import create_draft

console = Console()
load_dotenv()


def load_config(path: str = "config.yaml") -> dict:
    with open(path) as f:
        return yaml.safe_load(f)


def run(config: dict, dry_run: bool = False, limit: int = None, fetch_fulltext: bool = False):
    console.rule("[bold blue]🏀⚽ Sports News IT - Aggregatore Sportivo[/bold blue]")

    init_db()
    stats = get_stats()
    console.print(f"[dim]DB: {stats['total']} articoli processati totali[/dim]")

    # Fetch da tutte le fonti
    all_articles = []
    for source in config["sources"]:
        console.print(f"[cyan]🏃 Fetching:[/cyan] {source['name']}...")
        articles = fetch_source(source, max_age_hours=config["filtering"].get("max_age_hours", 24))
        all_articles.extend(articles)
        console.print(f"  → {len(articles)} articoli trovati")

    console.print(f"\n[bold]Totale fetchati:[/bold] {len(all_articles)}")

    # Filtra e deduplicati
    filtered = filter_articles(all_articles, config["filtering"])
    console.print(f"[bold]Dopo filtro:[/bold] {len(filtered)} articoli nuovi")

    if limit:
        filtered = filtered[:limit]

    if not filtered:
        console.print("[yellow]Nessun nuovo articolo rilevante.[/yellow]")
        return

    # Mostra tabella preview
    table = Table(title="Articoli da processare")
    table.add_column("#", style="dim")
    table.add_column("Titolo", max_width=55)
    table.add_column("Fonte")
    table.add_column("Score", justify="right", style="cyan")
    for i, art in enumerate(filtered, 1):
        table.add_row(str(i), art.title[:55], art.source, f"{art.relevance_score:.2f}")
    console.print(table)

    if dry_run:
        console.print("[yellow]Dry run - fermo qui (nessuna traduzione/pubblicazione)[/yellow]")
        return

    # Processa ogni articolo
    max_per_run = int(os.environ.get("MAX_ARTICLES_PER_RUN", 10))
    processed = 0

    for art in filtered[:max_per_run]:
        console.print(f"\n[bold]🔄 Processo:[/bold] {art.title[:60]}...")

        if fetch_fulltext and art.url:
            console.print("  [dim]Scarico testo completo...[/dim]")
            art.full_text = fetch_fulltext  # placeholder

        # Traduzione
        try:
            console.print("  [dim]Traduco in italiano...[/dim]")
            translated = translate_article(
                art,
                style_prompt=config["translation"]["style_prompt"],
                model=os.environ.get("OPENAI_MODEL", "gpt-4o"),
            )
            console.print(f"  [green]✓ Titolo:[/green] {translated['title_it'][:60]}")
        except Exception as e:
            console.print(f"  [red]✗ Traduzione fallita:[/red] {e}")
            continue

        # Salva su WordPress
        try:
            console.print("  [dim]Creo bozza WordPress...[/dim]")
            result = create_draft(art, translated, config["wordpress"])
            if result.get("status") != "skipped":
                wp_id = result.get("id")
                wp_url = os.environ.get("SPORTS_WP_URL", "").rstrip("/")
                if wp_id != "demo":
                    console.print(f"  [green]✓ Bozza #{wp_id}[/green]")
        except Exception as e:
            console.print(f"  [red]✗ WordPress:[/red] {e}")
            continue

        processed += 1
        mark_seen(art.url)

    console.print(f"\n[bold green]Finito! Processati {processed} articoli[/bold green]")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Sports News Aggregator")
    parser.add_argument("--dry-run", action="store_true", help="Mostra solo cosa faresti")
    parser.add_argument("--limit", type=int, default=None, help="Limita articoli")
    parser.add_argument("--fulltext", action="store_true", help="Scarica testo completo")
    parser.add_argument("--config", default="config.yaml", help="File config")
    args = parser.parse_args()

    config = load_config(args.config)
    run(config, dry_run=args.dry_run, limit=args.limit, fetch_fulltext=args.fulltext)
