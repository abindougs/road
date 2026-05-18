# Road Accident Prediction System

A full-stack web application built using Python Flask, Scikit-learn, and Bootstrap for predicting and analyzing road accidents.

## Features
- **Dashboard**: Summary statistics and modern trend graphs.
- **Upload Dataset**: Upload CSV to train the Machine Learning model.
- **Prediction**: Predict accident risk (HIGH/LOW) based on input features using a Random Forest Classifier.
- **Visualization**: Interactive charts using Chart.js and Plotly.
- **Rule Mining**: Apriori association rules display.
- **Add Data**: Manually insert data into the SQLite database.

## Prerequisites
- Python 3.8+
- Visual Studio Code

## How to Run in VS Code

1. **Open the Project Folder**
   Open the `road_accident_prediction` folder in VS Code.

2. **Create a Virtual Environment**
   Open a new terminal in VS Code (`Terminal > New Terminal`) and run:
   ```bash
   python -m venv venv
   ```

3. **Activate the Virtual Environment**
   - Windows:
     ```powershell
     .\venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the Flask App**
   ```bash
   python app.py
   ```

6. **View the Application**
   Open your browser and navigate to [http://127.0.0.1:5000](http://127.0.0.1:5000)
