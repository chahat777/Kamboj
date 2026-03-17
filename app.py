from flask import Flask, render_template, jsonify
import numpy as np
import time
import random

app = Flask(__name__)

# Configuration
SAMPLE_RATE = 10  # Samples per second
BUFFER_SIZE = 200 # How many points to show on the graph

# State variables
sensor_data = []
current_event = None
last_alert_time = 0

def generate_seismic_data():
    """
    Simulates a seismograph reading.
    Returns a tuple: (amplitude, event_type)
    """
    global current_event
    
    # 1. Base Noise (Background seismic activity)
    noise = np.random.normal(0, 0.5, 1)[0]
    
    # 2. Simulate an Event if one is active
    if current_event:
        # Decay the event intensity over time
        current_event['intensity'] *= 0.95
        
        if current_event['intensity'] < 0.1:
            current_event = None
        
        if current_event:
            if current_event['type'] == 'earthquake':
                noise += np.sin(time.time() * 20) * current_event['intensity']
            
            elif current_event['type'] == 'flood':
                noise += np.sin(time.time() * 2) * current_event['intensity']
            
            elif current_event['type'] == 'landslide':
                noise += np.random.normal(0, current_event['intensity'])

    return noise, current_event


def detect_disaster(amplitude):
    """
    Simple Threshold Detection Algorithm.
    """
    global current_event, last_alert_time
    
    if time.time() - last_alert_time < 2:
        return None

    if amplitude > 4.0:
        current_event = {'type': 'earthquake', 'intensity': 5.0}
        last_alert_time = time.time()
        return "EARTHQUAKE DETECTED"

    elif amplitude > 2.5:
        current_event = {'type': 'flood', 'intensity': 3.0}
        last_alert_time = time.time()
        return "FLOOD WARNING"

    elif amplitude > 1.5:
        current_event = {'type': 'landslide', 'intensity': 2.0}
        last_alert_time = time.time()
        return "LANDSLIDE WARNING"

    return None


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/data')
def get_data():
    global sensor_data
    
    amplitude, event = generate_seismic_data()
    sensor_data.append(amplitude)

    if len(sensor_data) > BUFFER_SIZE:
        sensor_data.pop(0)

    status = detect_disaster(amplitude)

    return jsonify({
        "data": sensor_data,
        "status": status,
        "current_event": event
    })


if __name__ == '__main__':
    app.run(debug=True)