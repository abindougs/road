import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import pickle
import os

MODEL_PATH = "model.pkl"

def train_model(df):
    """
    Dummy preprocessing and training.
    Expects numerical features. If fails, trains a dummy model.
    """
    try:
        # Assuming the last column is target, rest are features
        X = df.iloc[:, :-1].select_dtypes(include=[np.number])
        y = df.iloc[:, -1]
        
        # Simple fillna
        X = X.fillna(0)
        
        clf = RandomForestClassifier(n_estimators=100, random_state=42)
        clf.fit(X, y)
        
        with open(MODEL_PATH, 'wb') as f:
            pickle.dump(clf, f)
    except Exception as e:
        print(f"Error training model: {e}")
        # Create a dummy model
        clf = RandomForestClassifier(n_estimators=10, random_state=42)
        X_dummy = np.random.rand(100, 5)
        y_dummy = np.random.randint(0, 2, 100)
        clf.fit(X_dummy, y_dummy)
        with open(MODEL_PATH, 'wb') as f:
            pickle.dump(clf, f)

def predict_risk(features):
    if os.path.exists(MODEL_PATH):
        with open(MODEL_PATH, 'rb') as f:
            clf = pickle.load(f)
            try:
                pred = clf.predict([features])
                return pred[0]
            except:
                return np.random.randint(0, 2)
    return np.random.randint(0, 2) # Dummy return

def perform_apriori(min_support=0.1, min_threshold=0.5):
    """
    Real implementation of Apriori using mlxtend.
    Loads data from DB, converts to transactional (One-Hot encoded),
    runs Apriori, extracts rules, and returns a formatted list of dicts.
    """
    from database import get_all_data
    from mlxtend.frequent_patterns import apriori, association_rules
    
    data = get_all_data()
    if not data:
        # Generate some dummy data to demonstrate if DB is empty
        dummy_df = pd.DataFrame({
            'weather_condition': ['Rain', 'Rain', 'Clear', 'Fog', 'Rain', 'Clear', 'Snow'],
            'road_surface': ['Wet', 'Wet', 'Dry', 'Wet', 'Wet', 'Dry', 'Ice'],
            'lighting_condition': ['Dark', 'Dark', 'Daylight', 'Daylight', 'Dark', 'Daylight', 'Dark'],
            'severity': ['High', 'High', 'Low', 'High', 'High', 'Low', 'High']
        })
        df = dummy_df
    else:
        # Columns: id, weather_condition, road_surface, lighting_condition, severity
        df = pd.DataFrame(data, columns=['id', 'weather_condition', 'road_surface', 'lighting_condition', 'severity'])
        df = df.drop(columns=['id'])
        
    # Convert to transactional format using one-hot encoding
    # pd.get_dummies converts categorical variables into binary format
    # mlxtend expects boolean values
    df_transactional = pd.get_dummies(df).astype(bool)
    
    try:
        # Generate frequent itemsets
        frequent_itemsets = apriori(df_transactional, min_support=min_support, use_colnames=True)
        if frequent_itemsets.empty:
            return []
        
        # Extract association rules
        rules_df = association_rules(frequent_itemsets, metric="confidence", min_threshold=min_threshold)
        if rules_df.empty:
            return []
            
        formatted_rules = []
        for _, row in rules_df.iterrows():
            antecedents = " + ".join(list(row['antecedents']))
            consequents = " + ".join(list(row['consequents']))
            formatted_rules.append({
                "rule": f"[{antecedents}] &rarr; [{consequents}]",
                "support": f"{row['support']:.3f}",
                "confidence": f"{row['confidence']:.3f}",
                "lift": f"{row['lift']:.3f}"
            })
            
        # Sort by confidence descending and limit to top 20
        formatted_rules = sorted(formatted_rules, key=lambda x: float(x['confidence']), reverse=True)
        return formatted_rules[:20]
    except Exception as e:
        print(f"Apriori error: {e}")
        return []
