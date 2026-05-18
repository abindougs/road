import sqlite3
import os

DB_NAME = "database/accidents_v2.db"

def init_db():
    os.makedirs("database", exist_ok=True)
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS accident_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            location TEXT,
            weather TEXT,
            road_type TEXT,
            cause TEXT,
            vehicle_type TEXT,
            severity TEXT
        )
    ''')
    conn.commit()
    conn.close()

def insert_accident_data(data):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO accident_data (date, location, weather, road_type, cause, vehicle_type, severity)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (
        data.get('date'), 
        data.get('location'), 
        data.get('weather'), 
        data.get('road_type'), 
        data.get('cause'), 
        data.get('vehicle_type'),
        data.get('severity', 'Low')
    ))
    conn.commit()
    conn.close()

def get_all_data():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM accident_data')
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_summary_stats():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    try:
        cursor.execute('SELECT COUNT(*) FROM accident_data')
        total = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM accident_data WHERE severity="High"')
        high_severity = cursor.fetchone()[0]
    except:
        total = 0
        high_severity = 0
        
    conn.close()
    
    return {
        "total_accidents": total,
        "high_severity": high_severity,
        "low_severity": total - high_severity,
        "active_sensors": 42
    }
