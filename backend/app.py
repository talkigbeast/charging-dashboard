from flask import Flask, jsonify
from flask_cors import CORS
from datetime import datetime
import random

app = Flask(__name__)
CORS(app)

# 模拟数据生成
def generate_hourly_data():
    hours = [f"{h:02d}:00" for h in range(24)]
    return {
        "hours": hours,
        "power": [random.randint(500, 2500) for _ in range(24)],
        "amount": [random.randint(300, 1500) for _ in range(24)],
        "count": [random.randint(20, 150) for _ in range(24)]
    }

def generate_monthly_data():
    months = [f"{m}月" for m in range(1, 13)]
    return {
        "months": months,
        "power": [random.randint(30000, 80000) for _ in range(12)],
        "amount": [random.randint(20000, 50000) for _ in range(12)]
    }

def generate_station_rank():
    stations = ['广福路站', '七彩云南站', '奥宸站', '871站', '豪生站', '北二环站', '南站', '机场站']
    data = sorted(
        [{"name": s, "value": random.randint(2000, 8000)} for s in stations],
        key=lambda x: x["value"],
        reverse=True
    )
    return data

@app.route('/api/health')
def health():
    return jsonify({
        "status": "healthy",
        "service": "charging-dashboard-backend",
        "timestamp": datetime.now().isoformat()
    })

@app.route('/api/dashboard/stats')
def dashboard_stats():
    return jsonify({
        "today": {
            "charge_count": 1029,
            "power": 19260.58,
            "amount": 14199.90,
            "service_fee": 6267.84
        },
        "total": {
            "power": 50658000,
            "count": 2677029,
            "amount": 41467800,
            "service_fee": 16633400
        }
    })

@app.route('/api/dashboard/hourly')
def hourly_data():
    return jsonify(generate_hourly_data())

@app.route('/api/dashboard/monthly')
def monthly_data():
    return jsonify(generate_monthly_data())

@app.route('/api/dashboard/stations')
def station_rank():
    return jsonify(generate_station_rank())

@app.route('/api/dashboard/equipment-status')
def equipment_status():
    return jsonify([
        {"name": "空闲", "value": 1048, "color": "#00d4ff"},
        {"name": "充电中", "value": 735, "color": "#00ff88"},
        {"name": "已预约", "value": 580, "color": "#ffeb3b"},
        {"name": "故障", "value": 48, "color": "#ff5252"}
    ])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)