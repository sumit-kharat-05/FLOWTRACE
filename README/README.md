# FlowTrace

AI-Powered Financial Fraud Network & Money-Mule Detection System.

## Features

- CSV/XLSX transaction upload
- Data preprocessing
- Account feature engineering
- Isolation Forest anomaly detection
- Rule-based risk scoring
- NetworkX transaction graph
- Suspicious network detection
- Cytoscape.js visualization
- React dashboard
- FastAPI backend
- PostgreSQL support

## Transaction format

The uploaded CSV/XLSX file must contain:

- transaction_id
- sender
- receiver
- amount
- timestamp

## Backend

```bash
cd backend

python -m venv venv

# Windows
venv\Scripts\activate

pip install -r requirements.txt

uvicorn main:app --reload