# 🚀 IT Helpdesk AI Triage System

An AI-powered ticket prioritization system for IT support teams. Built with Flask, Scikit-learn, and Machine Learning.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.3.3-green.svg)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.3.0-orange.svg)

## 📋 Overview

This system automatically prioritizes IT support tickets using Machine Learning. It helps IT teams:
- **Reduce response times** by identifying urgent tickets
- **Improve SLA compliance** by prioritizing correctly
- **Save time** by automating manual triage



| Skill | Demonstrated |
|-------|--------------|
| Python Programming | ✅ ML pipeline, Flask API |
| Data Analysis | ✅ Pandas, Excel integration |
| Machine Learning | ✅ Naive Bayes classification |
| Web Development | ✅ Flask web interface |
| Testing & QA | ✅ Unit tests, bug documentation |
| IT Operations | ✅ Ticket management, triage |

## 🚀 Quick Start

### Prerequisites
- Python 3.8+

### Installation

```bash
# Clone the repository
git clone https://github.com/Fitse123/it-triage-ai.git
cd it-triage-ai

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Generate training data
python data\generate_mock_data.py

# Train the model
python train_model.py

# Run the web application
python app.py