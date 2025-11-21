# Build By Madan Ghalme
# Mini Real Estate Analysis Chatbot 

This repository is a **ready-to-run  for the Sigmavalue Full Stack Developer assignment.  
It contains a minimal Django backend and a React frontend. The project is packaged so you can expand it.

## What's included
- `backend/` — Django project skeleton with an `api` app that parses Excel/CSV (using pandas) and returns:
  - a short (mocked) text summary
  - JSON for chart (price/demand per year)
  - filtered table rows
- `frontend/` — React app skeleton (create-react-app style) that calls backend and displays:
  - summary text
  - Chart.js line chart
  - filtered table
  - download CSV option
- `sample_data/sample.csv` — small sample dataset to test.

## How to run (local)
### Backend
1. Create a virtualenv and install dependencies:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r backend/requirements.txt
```
2. Run migrations and start server:
```bash
cd backend
python manage.py migrate
python manage.py runserver 8000
```
3. By default the API will read `sample_data/sample.csv` if no file uploaded.

### Frontend
1. Install and run:
```bash
cd frontend
npm install
npm start
```
2. Open http://localhost:3000

## Notes
- The backend uses `pandas` to read Excel/CSV. For Excel support, install `openpyxl`.
- The README contains example API usage.
- This is a skeleton: integrate with OpenAI or deploy as bonus improvements.

