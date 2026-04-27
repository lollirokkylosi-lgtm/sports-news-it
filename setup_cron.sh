#!/bin/bash
# Sports News IT - Script di setup per cron/automazione
# Esegue il sistema e registra i log

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_FILE="$SCRIPT_DIR/sports_news.log"
ENV_FILE="$SCRIPT_DIR/.env"

cd "$SCRIPT_DIR"

# Funzione per loggare
log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

log "=== Avvio Sports News IT ==="

# Carica variabili d'ambiente
if [ -f "$ENV_FILE" ]; then
    export $(grep -v '^#' "$ENV_FILE" | xargs)
    log "Caricate variabili d'ambiente"
else
    log "⚠️ File .env non trovato!"
fi

# Esegui il programma
log "Esecuzione: python main.py"
python main.py --dry-run >> "$LOG_FILE" 2>&1

if [ $? -eq 0 ]; then
    log "✅ Esecuzione completata con successo"
else
    log "❌ Errore durante l'esecuzione"
fi

log "=== Fine esecuzione ==="

# Mantieni solo gli ultimi 1000 log (evita file troppo grandi)
tail -n 1000 "$LOG_FILE" > "${LOG_FILE}.tmp"
mv "${LOG_FILE}.tmp" "$LOG_FILE"