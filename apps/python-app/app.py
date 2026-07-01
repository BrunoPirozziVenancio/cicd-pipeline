from flask import Flask, jsonify
import pymysql
import os
from datetime import datetime

app = Flask(__name__)
server_name = os.environ.get('SERVER_NAME', 'backend')

def get_db_connection():
    return pymysql.connect(
        host=os.environ.get('DB_HOST', 'database'),
        user=os.environ.get('DB_USER', 'appuser'),
        password=os.environ.get('DB_PASS', 'apppass'),
        database=os.environ.get('DB_NAME', 'appdb'),
        connect_timeout=3
    )

@app.route('/')
def index():
    return jsonify({
        'server': server_name,
        'status': 'online',
        'timestamp': datetime.utcnow().isoformat()
    })

@app.route('/health')
def health():
    try:
        conn = get_db_connection()
        conn.close()
        return jsonify({'server': server_name, 'status': 'healthy', 'db': 'connected'})
    except Exception as e:
        return jsonify({'server': server_name, 'status': 'db_error', 'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
