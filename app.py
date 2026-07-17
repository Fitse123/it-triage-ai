from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import pandas as pd
import pickle
import os
import json
from datetime import datetime
import io

app = Flask(__name__)
CORS(app)

# Load model and vectorizer
model = None
vectorizer = None

def load_model():
    global model, vectorizer
    try:
        with open("priority_model.pkl", "rb") as f:
            model = pickle.load(f)
        with open("vectorizer.pkl", "rb") as f:
            vectorizer = pickle.load(f)
        return True
    except FileNotFoundError:
        return False

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@app.route('/upload')
def upload_page():
    """Upload page"""
    return render_template('upload.html')

@app.route('/results')
def results_page():
    """Results page"""
    return render_template('results.html')

@app.route('/api/predict', methods=['POST'])
def predict():
    """API endpoint for predicting ticket priority"""
    if not load_model():
        return jsonify({"error": "Model not trained yet. Please run train_model.py first."}), 500
    
    try:
        data = request.get_json()
        
        if 'tickets' in data:
            # Bulk prediction
            tickets = data['tickets']
            predictions = []
            
            for ticket in tickets:
                description = ticket.get('description', '')
                if description:
                    X = vectorizer.transform([description])
                    pred = model.predict(X)[0]
                    confidence = max(model.predict_proba(X)[0])
                    
                    predictions.append({
                        'description': description,
                        'priority': pred,
                        'confidence': round(confidence * 100, 2)
                    })
            
            return jsonify({
                'success': True,
                'predictions': predictions,
                'timestamp': datetime.now().isoformat()
            })
        
        elif 'description' in data:
            # Single prediction
            description = data['description']
            X = vectorizer.transform([description])
            pred = model.predict(X)[0]
            confidence = max(model.predict_proba(X)[0])
            
            return jsonify({
                'success': True,
                'description': description,
                'priority': pred,
                'confidence': round(confidence * 100, 2)
            })
        
        return jsonify({"error": "No tickets or description provided"}), 400
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/upload-csv', methods=['POST'])
def upload_csv():
    """Upload CSV file for bulk prediction"""
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400
    
    try:
        # Read CSV
        df = pd.read_csv(file)
        
        # Check required columns
        if 'Issue_Description' not in df.columns:
            return jsonify({"error": "CSV must contain 'Issue_Description' column"}), 400
        
        # Load model
        if not load_model():
            return jsonify({"error": "Model not trained"}), 500
        
        # Predict
        descriptions = df['Issue_Description'].fillna('').tolist()
        X = vectorizer.transform(descriptions)
        predictions = model.predict(X)
        confidences = model.predict_proba(X)
        
        # Add predictions to dataframe
        df['Predicted_Priority'] = predictions
        df['Confidence'] = [max(conf) for conf in confidences]
        df['Needs_Review'] = df['Confidence'] < 0.6
        
        # Save to memory
        output = io.BytesIO()
        df.to_excel(output, index=False, engine='openpyxl')
        output.seek(0)
        
        return send_file(
            output,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            as_attachment=True,
            download_name=f'predictions_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xlsx'
        )
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/dashboard-stats', methods=['GET'])
def dashboard_stats():
    """Get dashboard statistics"""
    try:
        # Load existing predictions if available
        if os.path.exists('all_tickets_with_predictions.xlsx'):
            df = pd.read_excel('all_tickets_with_predictions.xlsx')
            
            stats = {
                'total_tickets': len(df),
                'high_priority': len(df[df['Predicted_Priority'] == 'High']),
                'medium_priority': len(df[df['Predicted_Priority'] == 'Medium']),
                'low_priority': len(df[df['Predicted_Priority'] == 'Low']),
                'needs_review': len(df[df.get('Requires_Manual_Review', False) == True]),
                'avg_confidence': round(df['Confidence'].mean() * 100, 2) if 'Confidence' in df else 0,
                'departments': df['Department'].value_counts().head(5).to_dict() if 'Department' in df else {}
            }
            
            return jsonify({'success': True, 'stats': stats})
        else:
            return jsonify({'success': True, 'stats': {'total_tickets': 0}})
            
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/tickets', methods=['GET'])
def get_tickets():
    """Get all tickets with predictions"""
    try:
        if os.path.exists('all_tickets_with_predictions.xlsx'):
            df = pd.read_excel('all_tickets_with_predictions.xlsx')
            # Convert to JSON
            tickets = df.head(100).to_dict('records')
            return jsonify({'success': True, 'tickets': tickets})
        else:
            return jsonify({'success': True, 'tickets': []})
            
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)