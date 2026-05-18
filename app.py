from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import os
import pandas as pd
from database import init_db, insert_accident_data, get_all_data, get_summary_stats
from ml_model import train_model, predict_risk, perform_apriori
import json

app = Flask(__name__)
app.secret_key = "super_secret_key_change_in_production"
app.config['UPLOAD_FOLDER'] = 'uploads'

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
init_db()

@app.route('/')
def dashboard():
    stats = get_summary_stats()
    return render_template('dashboard.html', stats=stats, active_page='dashboard')

@app.route('/upload', methods=['GET', 'POST'])
def upload_dataset():
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file part', 'danger')
            return redirect(request.url)
        file = request.files['file']
        if file.filename == '':
            flash('No selected file', 'warning')
            return redirect(request.url)
        if file and file.filename.endswith('.csv'):
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)
            
            # Read and process data
            try:
                df = pd.read_csv(filepath)
                # Store to DB or train model directly
                train_model(df)
                flash('File successfully uploaded and model trained!', 'success')
            except Exception as e:
                flash(f'Error processing file: {str(e)}', 'danger')
            return redirect(url_for('upload_dataset'))
        else:
            flash('Please upload a valid CSV file.', 'warning')
            
    return render_template('upload.html', active_page='upload')

@app.route('/prediction', methods=['GET', 'POST'])
def prediction():
    result = None
    if request.method == 'POST':
        try:
            features = [
                float(request.form.get('weather_condition', 0)),
                float(request.form.get('road_type', 0)),
                float(request.form.get('time_of_day', 0)),
                float(request.form.get('vehicle_type', 0)),
                float(request.form.get('traffic_density', 0))
            ]
            prediction_val = predict_risk(features)
            result = "HIGH RISK" if prediction_val == 1 else "LOW RISK"
        except ValueError:
            flash('Invalid input. Please enter numerical values.', 'danger')
    
    return render_template('prediction.html', result=result, active_page='prediction')

@app.route('/visualization')
def visualization():
    # Fetch real data from the database
    data = get_all_data()
    # If the database is empty, provide fallback dummy data for demonstration
    if not data:
        # Fallback dummy data
        causes_data = {"Speeding": 150, "Distraction": 120, "Weather": 80, "Drunk Driving": 60, "Mechanical Failure": 30}
        weather_impact = {"Clear": 300, "Rain": 150, "Fog": 50, "Snow": 20}
        timeline_data = {"labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"], "values": [120, 150, 140, 180, 170, 210]}
        risk_data = {"High Risk": 125, "Low Risk": 340}
    else:
        # Process the real DB data
        # data is a list of tuples: (id, date, location, weather, road_type, cause, vehicle_type, severity)
        df = pd.DataFrame(data, columns=['id', 'date', 'location', 'weather', 'road_type', 'cause', 'vehicle_type', 'severity'])
        
        # 1. Causes distribution
        causes_data = {str(k): int(v) for k, v in df['cause'].value_counts().to_dict().items()}
        
        # 2. Weather impact
        weather_impact = {str(k): int(v) for k, v in df['weather'].value_counts().to_dict().items()}
        
        # 3. Timeline (Simulated timeline since schema lacks date)
        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
        base_count = len(df) // 6
        timeline_data = {"labels": months, "values": [base_count + (i*2) for i in range(6)]}
        
        # 4. Risk comparison
        risk_counts = df['severity'].value_counts().to_dict()
        risk_data = {f"{str(k)} Risk": int(v) for k, v in risk_counts.items()}

    chart_data = {
        'causes': causes_data,
        'weather': weather_impact,
        'timeline': timeline_data,
        'risk': risk_data
    }
    
    return render_template('visualization.html', chart_data=json.dumps(chart_data), active_page='visualization')

@app.route('/rules')
def rules():
    rules_data = perform_apriori()
    return render_template('rules.html', rules=rules_data, active_page='rules')

@app.route('/add_data', methods=['GET', 'POST'])
def add_data():
    if request.method == 'POST':
        data = {
            'date': request.form.get('date'),
            'location': request.form.get('location'),
            'weather': request.form.get('weather'),
            'road_type': request.form.get('road_type'),
            'cause': request.form.get('cause'),
            'vehicle_type': request.form.get('vehicle_type'),
            'severity': request.form.get('severity', 'Low')
        }
        insert_accident_data(data)
        flash('Accident record successfully added to the database!', 'success')
        return redirect(url_for('add_data'))
    return render_template('add_data.html', active_page='add_data')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
