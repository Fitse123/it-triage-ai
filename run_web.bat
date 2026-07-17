@echo off
echo 🚀 Starting IT Triage Web Application...

call venv\Scripts\activate

if not exist priority_model.pkl (
    echo 📊 Training model first...
    python data\generate_mock_data.py
    python train_model.py
)

echo 🌐 Starting web server at http://localhost:5000
python app.py