from flask import Flask, request, jsonify, render_template
import pandas as pd
import os

app = Flask(__name__)

# Load and prepare data
CSV_PATH = 'pokemon_gen9.csv'
if os.path.exists(CSV_PATH):
    df = pd.read_csv(CSV_PATH)
    # Ensure all columns needed for search are present and strings
    df['name_lower'] = df['name'].str.lower()
else:
    df = pd.DataFrame()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/search')
def search():
    query = request.args.get('q', '').lower()
    if not query:
        return jsonify([])
    
    # Simple partial match search
    results = df[df['name_lower'].str.contains(query, na=False)].head(10)
    
    # Select relevant columns for the frontend
    output = results[['id', 'name', 'types', 'hp', 'attack', 'defense', 'sprite_url']].to_dict(orient='records')
    return jsonify(output)

if __name__ == '__main__':
    app.run(debug=True, port=5000)

# For Vercel
app = app

