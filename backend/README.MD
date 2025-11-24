# Backend - Air Quality Dashboard

Server Flask che funge da proxy per l'API ZeroC e calcola le medie ponderate delle metriche di qualità dell'aria.

## Requisiti

- **Python**: 3.13 (o 3.10+)
- **pip**: gestore pacchetti Python

## Dipendenze

- Flask 3.0.0 - Web framework
- Flask-CORS 4.0.0 - Gestione CORS
- requests 2.31.0 - HTTP client per chiamate API

## Installazione
```bash
# Dalla cartella backend/
cd backend

# Crea ambiente virtuale
python -m venv venv

# Attiva ambiente virtuale
# Su Windows (Git Bash):
source venv/Scripts/activate
# Su Windows (CMD):
venv\Scripts\activate
# Su macOS/Linux:
source venv/bin/activate

# Installa dipendenze
pip install -r requirements.txt
```

## Avvio del server
```bash
python app.py
```

Il server sarà disponibile su: **http://localhost:5000**

## Variabili d'ambiente

Nessuna variabile d'ambiente richiesta. Il server usa configurazione predefinita:
- **PORT**: 5000
- **API_BASE_URL**: https://api.zeroc.green/v1

## Endpoint disponibili

- `GET /api/stations` - Lista di tutte le stazioni
- `GET /api/stations/:id` - Dettaglio stazione con le metriche

## Note implementative

## Test API con curl

Una volta avviato il server Flask, puoi testare gli endpoint con questi comandi:

### Lista stazioni
```bash
curl http://localhost:5000/api/stations
```

### Dettaglio stazione specifica
```bash
curl http://localhost:5000/api/stations/a6b0cd01-a76a-42bf-888d-7244cf1ab365
```

### Formattare il JSON in modo leggibile
```bash
curl http://localhost:5000/api/stations | python -m json.tool
```

Questi comandi verificano che:
- Il backend Flask risponde correttamente
- I dati vengono recuperati (mock)
- Le medie ponderate sono calcolate e aggiunte nel campo `weighted_averages`

### Calcolo media ponderata
La media ponderata viene calcolata sugli ultimi 7 giorni disponibili (su 10 totali), escludendo i giorni con `sample_size = 0`:
```
weighted_average = Σ(average * sample_size) / Σ(sample_size)
```

La stessa formula viene applicata per `min`, `average` e `max`.

## Struttura risposta

Il server aggiunge il campo `weighted_averages` a ogni metrica:
```json
{
  "metrics": {
    "pm25": {
      "daily": [...],
      "weighted_averages": {
        "weighted_min": 25.62,
        "weighted_average": 43.75,
        "weighted_max": 70.0
      }
    }
  }
}
```
## Gestione Edge Cases e dati mancanti

### Giorni con sample_size = 0
Esclusi automaticamente dal calcolo della media ponderata.

### Giorni con valori mancanti (null/None)
Esclusi dal calcolo. Se tutti i giorni sono invalidi, viene restituito `null`.

### Meno di 7 giorni disponibili
Il calcolo usa tutti i giorni disponibili (fino a un massimo di 7). Se ci sono solo 3-4 giorni validi, la media viene calcolata su quelli.

### Nessun giorno valido
Se non ci sono giorni con `sample_size > 0`, `weighted_averages` sarà `null` per quella metrica.
