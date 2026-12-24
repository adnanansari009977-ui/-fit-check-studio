# Fit Check Studio

A small virtual try-on size recommendation demo.

## Run the backend

```bash
python -m pip install -r requirements.txt
cd backend
python app.py
```

The API will be available at `http://localhost:5000`.

## Run the frontend

Open `frontend/index.html` in a browser, or serve it locally:

```bash
python -m http.server 8000 --directory frontend
```

Then visit `http://localhost:8000`.

## API

`POST /api/recommend-size`

```json
{
  "height_cm": 175,
  "weight_kg": 70,
  "fit": "regular",
  "category": "top"
}
```