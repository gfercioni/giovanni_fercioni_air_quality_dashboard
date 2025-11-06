from flask import Flask, jsonify
from flask_cors import CORS
import requests
from datetime import datetime, timedelta

app = Flask(__name__)
CORS(app)

BASE_URL = "https://api.zeroc.green/v1"

def calculate_weighted_average(daily_data, metric_key):
    """Calcola la media ponderata degli ultimi 7 giorni (esclusi sample_size=0)"""
    last_7_days = daily_data[-7:]
    
    valid_days = [
        day for day in last_7_days 
        if day.get('sample_size', 0) > 0 and day.get(metric_key) is not None
    ]
    
    if not valid_days:
        return None
    
    weighted_sum = sum(day[metric_key] * day['sample_size'] for day in valid_days)
    total_samples = sum(day['sample_size'] for day in valid_days)
    
    return round(weighted_sum / total_samples, 2) if total_samples > 0 else None

def generate_mock_data(station_id):
    """Genera dati mock se l'API non restituisce il dettaglio"""
    today = datetime.now().date()
    daily_data = []
    
    for i in range(10):
        date = today - timedelta(days=9-i)
        daily_data.append({
            "date": date.isoformat(),
            "min": round(10 + i * 2.5, 2),
            "average": round(25 + i * 3, 2),
            "max": round(45 + i * 4, 2),
            "sample_size": 100 + i * 10
        })
    
    return {
        "id": station_id,
        "metrics": {
            "pm25": {
                "name": "PM2.5",
                "unit": "µg/m³",
                "daily": daily_data
            },
            "pm10": {
                "name": "PM10",
                "unit": "µg/m³",
                "daily": daily_data
            },
            "no2": {
                "name": "NO2",
                "unit": "µg/m³",
                "daily": daily_data
            }
        }
    }

@app.route('/api/stations', methods=['GET'])
def get_stations():
    """Forward della lista stazioni"""
    try:
        response = requests.get(
            f"{BASE_URL}/stations/", 
            timeout=10,
            allow_redirects=True
        )
        response.raise_for_status()
        return jsonify(response.json()), response.status_code
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Errore nel recupero delle stazioni: {str(e)}"}), 500

@app.route('/api/stations/<station_id>', methods=['GET'])
def get_station_detail(station_id):
    """Forward del dettaglio stazione + calcolo medie ponderate"""
    try:
        # Prova prima con l'API reale
        response = requests.get(
            f"{BASE_URL}/stations/{station_id}/",
            timeout=10,
            allow_redirects=True
        )
        
        if response.status_code == 404:
            # Se non esiste, usa dati mock
            print(f"API endpoint non disponibile, uso dati mock per {station_id}")
            data = generate_mock_data(station_id)
        else:
            response.raise_for_status()
            data = response.json()
        
        # Calcola media ponderata per ogni metrica
        if 'metrics' in data:
            for metric_name, metric_data in data['metrics'].items():
                if 'daily' in metric_data and isinstance(metric_data['daily'], list):
                    daily_data = metric_data['daily']
                    
                    weighted_avgs = {}
                    for key in ['min', 'average', 'max']:
                        weighted_avgs[f'weighted_{key}'] = calculate_weighted_average(
                            daily_data, key
                        )
                    
                    data['metrics'][metric_name]['weighted_averages'] = weighted_avgs
        
        return jsonify(data), 200
        
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Errore nel recupero della stazione: {str(e)}"}), 500
    except Exception as e:
        return jsonify({"error": f"Errore interno: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)