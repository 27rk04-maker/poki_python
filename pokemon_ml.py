import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.preprocessing import LabelEncoder
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
import os

def prepare_data(df):
    # Select features
    features = ['hp', 'attack', 'defense', 'special_attack', 'special_defense', 'speed', 
                'height', 'weight', 'generation', 'is_mythical']
    
    X = df[features].copy()
    y = df['is_legendary'].astype(int)
    
    # Encode 'generation' and 'is_mythical' if they are strings/bools
    le = LabelEncoder()
    X['generation'] = le.fit_transform(X['generation'].astype(str))
    X['is_mythical'] = X['is_mythical'].astype(int)
    
    return X, y

def train_model(X, y):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    print("Training Random Forest Classifier...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    y_pred = model.predict(X_test)
    
    print("\nModel Evaluation:")
    print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    return model, X_test, y_test, y_pred

def plot_feature_importance(model, feature_names, output_path='plots/feature_importance.png'):
    importances = model.feature_importances_
    indices = np.argsort(importances)[::-1]
    
    plt.figure(figsize=(10, 6))
    plt.title("Feature Importance for Legendary Prediction")
    sns.barplot(x=importances[indices], y=[feature_names[i] for i in indices])
    plt.tight_layout()
    plt.savefig(output_path)
    print(f"Feature importance plot saved to {output_path}")

if __name__ == "__main__":
    csv_path = 'pokemon_gen9.csv'
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        X, y = prepare_data(df)
        model, X_test, y_test, y_pred = train_model(X, y)
        plot_feature_importance(model, X.columns.tolist())
        
        # Save model
        joblib.dump(model, 'legendary_predictor.joblib')
        print("Model saved to 'legendary_predictor.joblib'")
    else:
        print(f"Error: {csv_path} not found.")
