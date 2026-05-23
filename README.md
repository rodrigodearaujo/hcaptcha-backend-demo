# hCaptcha Backend Demo

This is a Flask-based backend demonstration for integrating hCaptcha verification.

## Prerequisites

- Python 3.9+
- hCaptcha Secret and Site Key

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file with your hCaptcha credentials:
   ```
   HCAPTCHA_SECRET=your_secret_key
   HCAPTCHA_SITEKEY=your_site_key
   ```

## Running the App

```bash
python app.py
```

The server will start on `http://localhost:5001`.
