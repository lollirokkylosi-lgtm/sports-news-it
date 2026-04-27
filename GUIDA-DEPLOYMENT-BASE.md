# 🏀⚽ Sports News IT - Guida al Deployment Base

Questa guida è pensata per chi **non ha mai programmato** e vuole mettere online il sistema `sports-news-it` in 10 minuti, usando solo **copia-incolla**.

Il sistema raccoglie notizie di **calcio e basket**, le traduce in italiano in stile giornalistico, e le salva su WordPress.

---

## 🎯 **Cosa faremo?**

1. **Scarichiamo** le notizie sportive da Gazzetta, Corriere, Sky, NBA e altre fonti
2. **Filtriamo** solo le notizie più rilevanti
3. **Traduciamo/Adattiamo** in italiano perfetto
4. **Pubblichiamo** come bozza su WordPress (o le mostriamo a video)

**Tutto in automatico!** 🚀

---

## 📋 **FASE 0: I tre "Oggetti Magici"**

Non devi capirli, devi solo ricordarti che esistono:

1. **VS Code** → Un programma per scrivere codice (usa solo i bottoni)
2. **Il Terminale** → Un rettangolo nero dove scriveremo 2 comandi (copia-incolla)
3. **Il Browser** → Chrome/Edge, per vedere il risultato

---

## 🚦 **FASE 1: Preparare lo spazio**

### Passo 1.1: Aprire la cartella dei file
- Trova la cartella `sports-news-it` sul tuo notebook
- Aprila e controlla di vedere:
  - `config.yaml`
  - `main.py`
  - Una cartella chiamata `ainews`

### Passo 1.2: Installare VS Code (se non ce l'hai)
- Vai su: [code.visualstudio.com](https://code.visualstudio.com/)
- Clicca **Download**
- Installa cliccando **Avanti / Next** sempre (non cambiare niente)

---

## 🛠️ **FASE 2: I dati segreti (File .env)**

### Passo 2.1: Copiare il template
- Nella cartella `sports-news-it`, cerca **`.env.example`**
- Aprilo con un doppio click
- **Seleziona tutto → Copia (Ctrl+C)**

### Passo 2.2: Creare il file vero
- Nella stessa cartella, crea un **Nuovo Documento di Testo**
- Nominalo esattamente **`.env`** (con il punto davanti!)
- Se Windows ti avvisa, dì **Sì**
- Apri `.env` e **incolla** (Ctrl+V) il testo

### Passo 2.3: Personalizza (Opzionale per ora)

```text
# WordPress (se vuoi pubblicare, altrimenti lascia stare)
SPORTS_WP_URL=https://tuosito.wordpress.com
SPORTS_WP_USERNAME=tuo_username
SPORTS_WP_APP_PASSWORD=xxxx xxxx xxxx xxxx

# OpenAI (serve per tradurre in italiano stile giornalistico)
OPENAI_API_KEY=sk-...  # Se non ce l'hai, chiedi o usa solo --dry-run
OPENAI_MODEL=gpt-4o    # Puoi cambiare in 3.5 per risparmiare
```

**Non hai OpenAI?** Nessun problema! Usa la modalità demo e leggerai gli articoli senza pubblicarli. La traduzione automatica non funzionerà, ma vedrai cosa il sistema ha trovato.

**Non vuoi pubblicare su WordPress?** Lascia pure le impostazioni WordPress così, il sistema funzionerà lo stesso e ti mostrerà gli articoli a video.

---

## 🧪 **FASE 3: Far partire tutto (Il momento magico)**

### Passo 3.1: Aprire VS Code
- Apri **Visual Studio Code**
- Clicca in alto: **File → Open Folder...**
- Scegli la cartella **`sports-news-it`** → **Select Folder**
- Vedrai l'elenco dei file a sinistra

### Passo 3.2: Aprire il Terminale
- In alto nel menu: **Terminal → New Terminal**
- Si aprirà un rettangolo nero in basso. **Non scriverci niente!**

### Passo 3.3: Installare le scatoline necessarie
Nel rettangolo nero, **copia esattamente questo** e premi **Invio**:

```bash
pip install -r requirements.txt
```

⏳ **Aspetta.** Vedrai delle scritte scorrere. Ci mette 1-3 minuti. 
Quando il cursore lampeggiante torna, è pronto.

*(Se dice errore "pip non è riconosciuto": devi installare Python da python.org e spuntare "Add to PATH" durante l'installazione)*

### Passo 3.4: Avviare in modalità Test! 🎉
Sempre nel rettangolo nero, **copia** questo e premi **Invio**:

```bash
python main.py --dry-run
```

Questo dice: *"Avvia il programma ma non pubblicare niente, mostrami solo cosa faresti"*.

### Passo 3.5: Guardare il risultato 🏀⚽
Il rettangolo nero mostrerà una tabella bellissima tipo questa:

```
🏀⚽ Sports News IT - Aggregatore Sportivo

DB: 47 articoli processati totali

Totale fetchati: 23
Dopo filtro: 8 articoli nuovi

┌─────────┬──────────────────────────────┬────────────────────┬───────┐
│ #       │ Titolo                       │ Fonte              │ Score │
├─────────┼──────────────────────────────┼────────────────────┼───────┤
│ 1       │ Inter, Marotta svela: "Stiamo │ Sky Sport - Calcio  │ 0.75  │
│         │ preparando il grande colpo...│                    │       │
│ 2       │ NBA, i Lakers su Antetokounm│ NBA Official       │ 0.82  │
│         │ bo...                        │                    │       │
└─────────┴──────────────────────────────┴────────────────────┴───────┘
```

**Hai appena messo online il sistema!** Funziona sul tuo notebook e ha già trovato 8 notizie sportive fresche! 🎊

---

## 🌍 **FASE 4: Vederlo come un vero sito (Opzionale)**

Se vuoi vedere una grafica web:

1. Nella cartella `sports-news-it`, c'è un file `dashboard.html` o `index.html`?
2. Tasto destro su quel file dentro VS Code
3. Scegli **"Open with Live Server"** 
   *(Se non c'è: in VS Code vai su Extensions e cerca "Live Server" di Ritwick Dey - gratis)*
4. Si aprirà Chrome/Edge con il sito!

*(Se non c'è un file HTML, non preoccuparti: il programma lavora lo stesso in background).*

---

## ⚙️ **FASE 5: Farlo funzionare tutti i giorni**

### Come tenerlo acceso:
1. Lascia **aperto VS Code**
2. Lascia **aperto il rettangolo nero (Terminale)**
3. Il computer deve essere **acceso** (non in stand-by)

### Come aggiornarlo ogni giorno (Metodo manuale):
- Ogni mattina, apri il rettangolo nero
- Premi **Freccia Su** (ti ripete: `python main.py --dry-run`)
- Premi **Invio**
- Leggi le nuove notizie sportive!

### Come farlo partire in AUTOMATICO (ogni 6 ore):
Vedi più avanti nella guida: *"Fase Extra: Automazione con Cron"*

### Come pubblicare davvero su WordPress:
1. Togli `--dry-run` dal comando:
   ```bash
   python main.py
   ```
2. Assicurati che nel file `.env` ci siano i dati WordPress corretti
3. Le bozze appariranno magicamente su WordPress!

---

## 🔧 **FASE 6: Personalizzare (Cose carine da fare)**

### Cambiare le squadre da seguire
Modifica il file `config.yaml` e aggiungi le tue keyword preferite:

```yaml
keywords_boost:
  ["juventus", "inter", "milan", "napoli", "roma",
   "lazio", "atalanta", "fiorentina", "basket", "nba"]
```

### Aggiungere nuove fonti RSS
Nel file `config.yaml`, aggiungi:

```yaml
sources:
  - name: "Mio Sito Sportivo Preferito"
    url: "https://www.miosito.it/rss.xml"
    type: rss
    weight: 1.0
```

### Cambiare la lingua AI (risparmiare)
Nel file `.env`, cambia:
```text
OPENAI_MODEL=gpt-3.5-turbo
```
Costa 1/10 di gpt-4o e va quasi uguale bene!

---

## 🚨 **PROBLEMI COMUNI (e soluzioni)**

| Cosa succede | Perché accade | Soluzione |
|--------------|---------------|-----------|
| **"pip non è riconosciuto"** | Manca Python | Installa Python da python.org (spunta "Add to PATH") |
| **Errore Red ❌ nel terminale** | Errore di battitura | Ricopia i comandi, non scriverli a mano |
| **Nessun articolo trovato** | Filtro troppo severo | Abbassa `min_relevance_score` in `config.yaml` a 0.4 |
| **Errore OpenAI API** | Manca la chiave | Per ora usa `--dry-run` senza pubblicare |
| **Errore WordPress** | Credenziali sbagliate | Controlla username e app_password | 
| **Errore SSL/HTTP** | Problema rete | Prova a staccare VPN o proxy |

**Se tutto sembra bloccato:**
Premi `Ctrl+C` nel terminale nero per fermare tutto, poi riprova.

---

## 🔄 **Fasi Extra: Automazione (Pro)

### Automazione con Cron (Windows Task Scheduler)

Vuoi che il sistema parta da solo ogni mattina alle 8?

**Su Windows:**
1. Apri **Task Scheduler** (Cerca nel menu Start)
2. Clicca **Create Basic Task**
3. Nome: "Sports News IT"
4. Trigger: Daily → Ora: 08:00
5. Action: Start a program
6. Program/script: `cmd.exe`
7. Arguments: 
   ```cmd
   /c cd /d C:\percorso\sports-news-it && python main.py
   ```

**Su Mac/Linux:**
Nel terminale:
```bash
crontab -e
```
Aggiungi questa riga (ogni giorno alle 8):
```bash
0 8 * * * cd /percorso/sports-news-it && /usr/bin/python3 main.py >> log.txt 2>&1
```

---

## 📊 **Come leggere l'output**

Quando fai `--dry-run`, vedrai:

```
🏀⚽ Sports News IT - Aggregatore Sportivo

Totale fetchati: 23        ← Ha letto 23 notizie dai siti
Dopo filtro: 8            ← Ne ha tenute 8 (le più rilevanti)

Titolo: Inter, Marotta...   ← Titolo trovato
Score: 0.82                 ← Rilevanza (più vicino a 1 = meglio)
```

**Punteggi:**
- `0.8 - 1.0` = Notizia importantissima ⭐⭐⭐
- `0.6 - 0.8` = Notizia interessante ⭐⭐
- `0.4 - 0.6` = Notizia normale ⭐

---

## 💰 **Costi (se pubblichi su WordPress con AI)**

**OpenAI (per tradurre 10 articoli al giorno):**
- gpt-4o: ~€0.50/mese
- gpt-3.5-turbo: ~€0.05/mese
- *Costo quasi zero per un blog personale*

**Alternativa gratis:**
Usa `--dry-run` e copia-incolla gli articoli manualmente!

---

## 🎓 **RIASSUNTO PER STAMPARE (Appendilo al PC)**

```
========================================
   SPORTS NEWS IT - GUIDA VELOCE
========================================

✅ 1. Apri VS Code nella cartella
✅ 2. File → New Terminal
✅ 3. pip install -r requirements.txt → Invio
✅ 4. python main.py --dry-run → Invio
✅ 5. Guarda le notizie sportive!

Per pubblicare su WordPress:
- Configura .env con i dati WP
- python main.py (senza --dry-run)

Per farlo partire tutti i giorni:
- Usa Windows Task Scheduler o crontab

========================================
```

---

## 🎨 **Cosa fa il sistema esattamente?**

1. **Legge** Gazzetta, Corriere, Sky, NBA
2. **Filtra** via Messi, Ronaldo, LeBron (solo calcio/basket)
3. **Traduce** in italiano perfetto stile giornalistico
4. **Formatta** con titoli accattivanti
5. **Pubblica** come bozza su WordPress (o te le fa leggere)

**Risultato:** 10 minuti di setup → Notizie sportive fresche ogni giorno! 🏆

---

## 🆘 **Hai bisogno di aiuto?**

Controlla:
- ✅ Il file `.env` esiste (è uguale a `.env.example`)
- ✅ Hai fatto `pip install -r requirements.txt`
- ✅ Il terminale è aperto nella cartella giusta
- ✅ Non ci sono errori di battitura nei comandi

**Ricorda:** Il sistema funziona sia per calcio che per basket! ⚽🏀

Buon divertimento con Sports News IT! 🎉⚽🏀