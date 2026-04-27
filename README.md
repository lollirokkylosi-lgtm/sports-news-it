/**
 * Sports News IT 🏀⚽ 
 * Aggregatore di notizie sportive (Calcio & Basket) in Italiano
 */

## Cos'è

Sports News IT è un sistema che raccoglie notizie sportive (calcio e basket) da fonti RSS, le filtra, le traduce in italiano e le pubblica come bozze su WordPress. 

**Perfetto per:**
- 📰 Blog sportivi
- 📱 Pagine Facebook/Instagram
- 📧 Newsletter sportive
- ⚽🔥 Appassionati di Serie A, Champions, NBA, Eurolega

## Funzionalità

✅ **Aggregazione RSS** - Oltre 15 fonti italiane ed estere  
✅ **Filtraggio intelligente** - Algoritmo di punteggio per rilevanza  
✅ **Traduzione IA** - Formattazione stile giornalismo sportivo  
✅ **WordPress** - Crea bozze pronte per la pubblicazione  
✅ **Locale** - Funziona sul tuo PC senza cloud  

## Installazione Veloce

### 1. Configurazione iniziale
```bash
# Entra nella cartella
cd /root/.openclaw/workspace/sports-news-it

# Copia il file di configurazione delle password
cp .env.example .env

# Modifica .env con le tue API (OpenAI, WordPress)
```

### 2. Installa le dipendenze
```bash
pip install -r requirements.txt
```

### 3. Avvio (Modalità Test)
```bash
python main.py --dry-run
```

Questo mostra gli articoli senza pubblicarli.

### 4. Avvio Reale
```bash
python main.py
```

## Fonti RSS incluse

### Calcio Italiano
- 🇮🇹 Gazzetta dello Sport
- 🇮🇹 Corriere dello Sport  
- 🇮🇹 Tuttosport
- 🇮🇹 Sky Sport Calcio
- 🇮🇹 Serie A (legaseriea.it)

### Basket
- 🏀 Gazzetta Basket
- 🏀 Basket Magazine
- 🏀 Sportando
- 🏀 NBA Official
- 🏀 Eurohoops

### Calcio Internazionale
- 🌍 BBC Football
- 🌍 ESPN Soccer

## Configurazione

### File `.env`
```text
# WordPress (opzionale)
SPORTS_WP_URL=https://tuosito.wordpress.com
SPORTS_WP_USERNAME=admin
SPORTS_WP_APP_PASSWORD=xxxx xxxx xxxx xxxx

# OpenAI per traduzioni
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o  # oppure gpt-3.5-turbo per risparmiare
```

### File `config.yaml`
Personalizza fonti, keyword e punteggi di rilevanza.

## Comandi Utili

```bash
# Test - mostra cosa farebbe
python main.py --dry-run

# Limita a 5 articoli
python main.py --limit 5

# Help completo
python main.py --help
```

## Personalizzazione

### Aggiungere nuove fonti RSS
Modifica `config.yaml`, sezione `sources`:

```yaml
sources:
  - name: "Mio Sito Sportivo"
    url: "https://www.miosito.it/rss.xml"
    type: rss
    weight: 1.0
```

### Modificare le keyword
In `config.yaml` → `filtering` → `keywords_boost`:

```yaml
keywords_boost:
  ["juventus", "milan", "inter", "napoli", ...]
```

## AI (Intelligenza Artificiale)

Il sistema usa OpenAI per tradurre. Puoi usare:
- **gpt-4o** (qualità massima)
- **gpt-3.5-turbo** (più economico)
- **Claude 3.5 Sonnet** (modifica translator.py)
- **Gemini 1.5** (modifica translator.py)

## Risparmio Costi

Per ridurre i costi OpenAI:
1. Usa `gpt-3.5-turbo` (costa 1/10 di gpt-4o)
2. Limita `MAX_ARTICLES_PER_RUN` nel `.env`
3. Imposta `min_relevance_score` a 0.6 (meno articoli)

## Docker

```bash
# Build
docker build -t sports-news-it .

# Run
docker run -it \
  --env-file .env \
  -v $(pwd)/data:/app/data \
  sports-news-it
```

## Licenza

MIT - Usalo liberamente!

## Struttura File

```
sports-news-it/
├── main.py              # Programma principale
├── config.yaml          # Fonti RSS e filtri
├── requirements.txt     # Dipendenze Python
├── ainews/
│   ├── fetcher.py      # Scarica RSS
│   ├── filter.py       # Algoritmo di filtraggio
│   ├── translator.py   # Traduzione IA
│   ├── wordpress.py    # Pubblicazione WP
│   └── storage.py      # Database SQLite
└── .env.example        # Template password
```

## Risoluzione Problemi

**Errore: "feedparser not found"**
```bash
pip install -r requirements.txt
```

**Errore WordPress:**
- Controlla che WP_URL sia corretta
- Verifica username e app_password  
- Vai su WP: Utente → Impostazioni → App Passwords

**Nessun articolo trovato:**
- Aumenta `max_age_hours` in config.yaml
- Abbassa `min_relevance_score`
- Controlla che le fonti RSS funzionino

## Prossimi Sviluppi

- [ ] Telegram Bot per notifiche
- [ ] Slack integration
- [ ] Email newsletter
- [ ] Categorie multiple (Serie A, B, Champions...)
- [ ] Statistiche dashboard
- [ ] Telegram

## Autore

Creato per aggregazione sportiva locale - Modifica e migliora liberamente!
