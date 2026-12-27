# Potato Disease Detection API + Groq LLM

A modular FastAPI project that classifies potato leaf images using the supplied
MobileNetV2 Keras model and can generate a farmer-friendly explanation using
Groq (`langchain-groq`).

## Project layout

```text
app/
├── main.py
├── core/config.py
├── api/routes/
│   ├── prediction.py
│   └── explanation.py
├── schemas/
│   ├── prediction.py
│   └── explanation.py
├── models/classifier.py
├── services/
│   ├── prediction_service.py
│   └── llm_service.py
├── llm/
│   ├── client.py
│   └── prompts.py
└── utils/image_processor.py

potato_model_mobileNetV2_v1.keras
frontend.html
.env.example
requirements.txt
```

## Setup (Windows PowerShell)

1. Create and activate a virtual environment:

   ```powershell
   py -3.13 -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   Use a Python version supported by your installed TensorFlow build.

2. Install dependencies:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

3. Create your local environment file:

   ```powershell
   Copy-Item .env.example .env
   ```

   Add your Groq API key to `.env`. Do not commit `.env` to Git.

4. Start the API from the project root:

   ```powershell
   uvicorn app.main:app --reload
   ```

5. Open Swagger UI at <http://127.0.0.1:8000/docs>.

## Endpoints

### `POST /api/v1/predict`

Multipart form upload with field name `file`.

Example response:

```json
{
  "category": "Early Blight",
  "confidence": 96.45
}
```

The category and confidence are the model output. The confidence is expressed
as a percentage and is not a guarantee of diagnostic accuracy.

### `POST /api/v1/explain`

JSON request:

```json
{
  "category": "Early Blight",
  "confidence": 96.45
}
```

Returns a generated explanation. This endpoint requires a valid `GROQ_API_KEY`
in `.env`. Prediction remains available even when Groq is not configured.

## Frontend

`frontend.html` is retained from the original project. It calls the original
`POST /predict` endpoint, which is preserved as a backward-compatible route
alongside `/api/v1/predict`.

For the modular API, update the frontend URL to
`http://127.0.0.1:8000/api/v1/predict`. To display LLM explanations, call
`POST /api/v1/explain` with the returned category and numeric confidence.

## Important notes

- The original Keras model and original MobileNetV2 preprocessing dimensions
  (256 x 256) and class order are preserved.
- Model loading is cached and performed during application startup.
- The LLM explains the classifier output; it does not inspect the image itself.
- Do not rely on generated text as a definitive diagnosis or as a substitute
  for local agricultural advice.
- Restrict CORS origins before deployment.
