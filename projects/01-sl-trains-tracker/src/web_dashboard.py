"""
Web Dashboard for SL Trains Tracker
Simple Flask-based web interface
"""

from flask import Flask, render_template_string, jsonify
from datetime import datetime
import logging


# HTML template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SL Trains Tracker</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #333;
            padding: 20px;
            min-height: 100vh;
        }

        .container {
            max-width: 900px;
            margin: 0 auto;
        }

        .header {
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            margin-bottom: 20px;
            text-align: center;
        }

        h1 {
            color: #667eea;
            margin-bottom: 10px;
            font-size: 2.5em;
        }

        .status {
            display: inline-block;
            padding: 8px 20px;
            border-radius: 20px;
            font-weight: bold;
            margin-top: 10px;
        }

        .status.active {
            background: #4ade80;
            color: white;
        }

        .status.inactive {
            background: #94a3b8;
            color: white;
        }

        .led-indicator {
            display: inline-block;
            width: 40px;
            height: 40px;
            border-radius: 50%;
            margin: 10px;
            border: 3px solid #ccc;
            transition: all 0.3s;
        }

        .led-indicator.on {
            background: #ef4444;
            box-shadow: 0 0 20px #ef4444;
            border-color: #dc2626;
        }

        .led-indicator.off {
            background: #e5e7eb;
        }

        .trains-container {
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            margin-bottom: 20px;
        }

        .train-row {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 20px;
            margin: 10px 0;
            background: #f8fafc;
            border-radius: 10px;
            border-left: 5px solid #667eea;
            transition: all 0.3s;
        }

        .train-row:hover {
            transform: translateX(5px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }

        .train-row.alert {
            border-left-color: #ef4444;
            background: #fef2f2;
        }

        .train-line {
            font-size: 1.5em;
            font-weight: bold;
            color: #667eea;
            min-width: 60px;
        }

        .train-destination {
            flex-grow: 1;
            padding: 0 20px;
            font-size: 1.2em;
        }

        .train-time {
            font-size: 1.3em;
            font-weight: bold;
            color: #10b981;
            min-width: 100px;
            text-align: right;
        }

        .train-time.alert {
            color: #ef4444;
        }

        .no-trains {
            text-align: center;
            padding: 40px;
            color: #94a3b8;
            font-size: 1.2em;
        }

        .last-update {
            text-align: center;
            color: #64748b;
            margin-top: 20px;
            font-size: 0.9em;
        }

        .loading {
            text-align: center;
            padding: 40px;
            font-size: 1.2em;
            color: #667eea;
        }

        @keyframes flash {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.3; }
        }

        .led-indicator.flashing {
            animation: flash 1s infinite;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🚆 SL Trains Tracker</h1>
            <div class="led-indicator" id="ledIndicator"></div>
            <div class="status" id="status">Loading...</div>
            <p id="stationInfo" style="margin-top: 15px; color: #64748b;"></p>
        </div>

        <div class="trains-container">
            <h2 style="margin-bottom: 20px; color: #667eea;">Next Trains</h2>
            <div id="trainsContainer">
                <div class="loading">Loading train data...</div>
            </div>
            <div class="last-update" id="lastUpdate"></div>
        </div>
    </div>

    <script>
        function updateDashboard() {
            fetch('/api/status')
                .then(response => response.json())
                .then(data => {
                    // Update status
                    const statusEl = document.getElementById('status');
                    statusEl.textContent = data.active ? 'Active' : 'Inactive';
                    statusEl.className = 'status ' + (data.active ? 'active' : 'inactive');

                    // Update station info
                    document.getElementById('stationInfo').textContent =
                        `Station: ${data.station_id}`;

                    // Update LED indicator
                    const ledEl = document.getElementById('ledIndicator');
                    if (data.led.is_flashing) {
                        ledEl.className = 'led-indicator flashing on';
                    } else if (data.led.is_on) {
                        ledEl.className = 'led-indicator on';
                    } else {
                        ledEl.className = 'led-indicator off';
                    }

                    // Update trains
                    const trainsContainer = document.getElementById('trainsContainer');

                    if (data.trains.length === 0) {
                        trainsContainer.innerHTML =
                            '<div class="no-trains">No trains in the next hour</div>';
                    } else {
                        trainsContainer.innerHTML = data.trains.map((train, i) => {
                            const isAlert = train.minutes_away !== null &&
                                          train.minutes_away <= data.alert_threshold;

                            return `
                                <div class="train-row ${isAlert ? 'alert' : ''}">
                                    <div class="train-line">Line ${train.line}</div>
                                    <div class="train-destination">to ${train.destination}</div>
                                    <div class="train-time ${isAlert ? 'alert' : ''}">
                                        ${train.display_time}
                                        ${isAlert ? ' 🔴' : ''}
                                    </div>
                                </div>
                            `;
                        }).join('');
                    }

                    // Update timestamp
                    const now = new Date();
                    document.getElementById('lastUpdate').textContent =
                        `Last updated: ${now.toLocaleTimeString()}`;
                })
                .catch(error => {
                    console.error('Error fetching data:', error);
                    document.getElementById('trainsContainer').innerHTML =
                        '<div class="no-trains">Error loading train data</div>';
                });
        }

        // Update immediately and then every 10 seconds
        updateDashboard();
        setInterval(updateDashboard, 10000);
    </script>
</body>
</html>
"""


def create_app(tracker):
    """Create Flask app with tracker instance"""
    app = Flask(__name__)
    app.logger.setLevel(logging.WARNING)

    @app.route('/')
    def index():
        """Render dashboard"""
        return render_template_string(HTML_TEMPLATE)

    @app.route('/api/status')
    def status():
        """Get current tracker status"""
        trains = tracker.get_next_trains()

        return jsonify({
            'active': tracker.is_active_time(),
            'station_id': tracker.config['sl_api']['site_id'],
            'alert_threshold': tracker.config['led']['alert_minutes'],
            'led': tracker.led.get_status(),
            'trains': trains,
            'current_train': tracker.current_train,
            'timestamp': datetime.now().isoformat()
        })

    return app


def start_dashboard(tracker, port=8080):
    """
    Start web dashboard

    Args:
        tracker: TrainTracker instance
        port: Port to run on
    """
    app = create_app(tracker)
    app.run(host='0.0.0.0', port=port, debug=False)


if __name__ == "__main__":
    print("Web dashboard should be started from train_tracker.py with --web flag")
