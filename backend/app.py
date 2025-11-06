from flask import Flask, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

BASE_URL = "https://api.zeroc.green/v1"

def calculate_weighted_average(data_points, metric_key):
    """Calcola la media ponderata degli ultimi 7 giorni (esclusi sample_size=0)"""
    
    # CASO CON MENO DI 10 GG
    available_days = len(data_points)
    days_to_use = min(7, available_days)
    
    last_days = data_points[-days_to_use:] if available_days > 0 else []
    
    # CICLO DEI GG con Valore valido
    valid_days = [
        day for day in last_days 
        if day.get('sample_size', 0) > 0 
        and day.get(metric_key) is not None
        and isinstance(day.get(metric_key), (int, float))
    ]
    
    # IN CASO no GG validi
    if not valid_days:
        return None
    
    # SOMMA PONDERATA
    weighted_sum = sum(day[metric_key] * day['sample_size'] for day in valid_days)
    total_samples = sum(day['sample_size'] for day in valid_days)
    
    # check della divisione per ZERO
    if total_samples == 0:
        return None
    
    return round(weighted_sum / total_samples, 2)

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
        # SENZA slash!
        response = requests.get(
            f"{BASE_URL}/stations/{station_id}",
            timeout=10,
            allow_redirects=True
        )
        response.raise_for_status()
        
        data = response.json()
        
        # CalcolaCICLO PER CALCORALE LA MDIA PONDERATA 
        if 'metrics' in data and isinstance(data['metrics'], list):
            for metric in data['metrics']:
                if 'data_points' in metric and isinstance(metric['data_points'], list):
                    data_points = metric['data_points']
                    
                    # CALCOLO MIN MAX E MEDIA
                    weighted_avgs = {}
                    for key in ['min', 'average', 'max']:
                        weighted_avgs[f'weighted_{key}'] = calculate_weighted_average(
                            data_points, key
                        )
                    
                    # AGGIUNGI MEDIE PESATE
                    metric['weighted_averages'] = weighted_avgs
        
        return jsonify(data), 200
        
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Errore nel recupero della stazione: {str(e)}"}), 500
    except Exception as e:
        return jsonify({"error": f"Errore interno: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)