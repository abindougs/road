from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, send_file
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

@app.route('/download_report')
def download_report():
    report_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Road_Accident_Prediction_System_Report.docx')
    if not os.path.exists(report_path):
        try:
            from build_word_doc import main as build_doc
            build_doc()
        except Exception as e:
            flash(f"Error compiling report: {str(e)}", "danger")
            return redirect(url_for('dashboard'))
            
    return send_file(report_path, as_attachment=True, download_name="Road_Accident_Prediction_System_Report.docx")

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
    
    # Extract query filters
    filter_weather = request.args.get('weather')
    filter_road_type = request.args.get('road_type')
    filter_severity = request.args.get('severity')
    
    # Load into DataFrame (either database rows or synthetic data if empty)
    if not data:
        # Generate synthetic dataset to filter on if database is empty
        import numpy as np
        np.random.seed(42)
        n_samples = 500
        weathers = np.random.choice(['Clear', 'Rain', 'Snow', 'Fog', 'Severe Storm'], size=n_samples, p=[0.5, 0.3, 0.1, 0.07, 0.03])
        road_types = np.random.choice(['Highway', 'Urban Street', 'Rural Road', 'Intersection'], size=n_samples, p=[0.4, 0.3, 0.2, 0.1])
        severities = np.random.choice(['High', 'Low'], size=n_samples, p=[0.3, 0.7])
        causes = np.random.choice(['Speeding', 'Distraction', 'Drunk Driving', 'Weather', 'Mechanical Failure', 'Other'], size=n_samples, p=[0.35, 0.25, 0.15, 0.15, 0.07, 0.03])
        
        months_choices = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
        months = np.random.choice(months_choices, size=n_samples, p=[0.15, 0.16, 0.17, 0.18, 0.16, 0.18])
        
        df = pd.DataFrame({
            'id': range(n_samples),
            'date': months,
            'location': ['Simulated'] * n_samples,
            'weather': weathers,
            'road_type': road_types,
            'cause': causes,
            'vehicle_type': np.random.choice(['Passenger Car', 'Motorcycle', 'Commercial Truck', 'Bus', 'Bicycle'], size=n_samples),
            'severity': severities
        })
    else:
        df = pd.DataFrame(data, columns=['id', 'date', 'location', 'weather', 'road_type', 'cause', 'vehicle_type', 'severity'])
        
    # Apply filtering
    if filter_weather and filter_weather != 'All':
        df = df[df['weather'] == filter_weather]
    if filter_road_type and filter_road_type != 'All':
        df = df[df['road_type'] == filter_road_type]
    if filter_severity and filter_severity != 'All':
        df = df[df['severity'] == filter_severity]

    # Process and aggregate metrics for Chart.js
    if df.empty:
        causes_data = {}
        weather_impact = {}
        timeline_data = {"labels": [], "values": []}
        risk_data = {}
    else:
        # 1. Causes distribution
        causes_data = {str(k): int(v) for k, v in df['cause'].value_counts().to_dict().items()}
        
        # 2. Weather impact
        weather_impact = {str(k): int(v) for k, v in df['weather'].value_counts().to_dict().items()}
        
        # 3. Timeline
        months_list = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        timeline_values = [0] * 12
        has_real_dates = False
        
        try:
            # Attempt to parse date string format to extract month abbreviation
            parsed_months = pd.to_datetime(df['date'], errors='coerce').dt.strftime('%b')
            if parsed_months.notna().any():
                has_real_dates = True
                for i, m in enumerate(months_list):
                    timeline_values[i] = int((parsed_months == m).sum())
            else:
                # If date column has simulated text labels like 'Jan', 'Feb' directly
                if df['date'].isin(months_list).any():
                    has_real_dates = True
                    for i, m in enumerate(months_list):
                        timeline_values[i] = int((df['date'] == m).sum())
        except Exception:
            pass
            
        if not has_real_dates:
            # Fallback spread over first 6 months
            timeline_labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
            base_count = len(df) // 6
            timeline_values = [base_count + (i*2) for i in range(6)]
            timeline_data = {"labels": timeline_labels, "values": timeline_values}
        else:
            # Filter down to months that actually have data to keep chart clean
            active_months = [months_list[i] for i in range(12) if timeline_values[i] > 0 or i < 6]
            active_values = [timeline_values[i] for i in range(12) if timeline_values[i] > 0 or i < 6]
            timeline_data = {"labels": active_months, "values": active_values}
            
        # 4. Risk comparison
        risk_counts = df['severity'].value_counts().to_dict()
        risk_data = {f"{str(k)} Risk": int(v) for k, v in risk_counts.items()}

    chart_data = {
        'causes': causes_data,
        'weather': weather_impact,
        'timeline': timeline_data,
        'risk': risk_data
    }
    
    # Return filter values to template so they persist in the filter fields
    active_filters = {
        'weather': filter_weather or 'All',
        'road_type': filter_road_type or 'All',
        'severity': filter_severity or 'All'
    }
    
    return render_template('visualization.html', chart_data=json.dumps(chart_data), active_filters=active_filters, active_page='visualization')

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
