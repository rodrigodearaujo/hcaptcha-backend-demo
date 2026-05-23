import os
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

# Load environment variables from .env file, overriding existing ones
load_dotenv(override=True)

app = Flask(__name__)

# Configure CORS to allow requests from localhost:3000 and localhost:5173 (Vite default)
CORS(app, resources={r"/api/*": {"origins": ["http://localhost:3000", "http://localhost:5173"]}})

# Load environment variables and trim whitespace
HCAPTCHA_SECRET = os.getenv("HCAPTCHA_SECRET", "").strip()
HCAPTCHA_SITEKEY = os.getenv("HCAPTCHA_SITEKEY", "").strip()
VERIFY_URL = "https://hcaptcha.com/siteverify"

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    print(f"DEBUG: Received data keys: {list(data.keys()) if data else 'None'}")

    if not data:
        return jsonify({"success": False, "message": "Missing request body"}), 400

    email = data.get('email')
    password = data.get('password')
    # Accept both hcaptcha_token (original plan) and captchaToken (current frontend)
    hcaptcha_token = data.get('hcaptcha_token') or data.get('captchaToken')

    if not hcaptcha_token:
        print("DEBUG: hCaptcha token is missing")
        return jsonify({"success": False, "message": "hCaptcha token is required"}), 400

    # Trim the token just in case
    hcaptcha_token = hcaptcha_token.strip()

    # Get client IP address
    client_ip = request.remote_addr

    # Prepare data for hCaptcha verification
    verify_data = {
        'secret': HCAPTCHA_SECRET,
        'response': hcaptcha_token,
        'sitekey': HCAPTCHA_SITEKEY,
        'remoteip': client_ip
    }

    print(f"DEBUG: Verifying with hCaptcha...")
    print(f"DEBUG: Secret (first 5): {HCAPTCHA_SECRET[:5]}...")
    print(f"DEBUG: Sitekey: {HCAPTCHA_SITEKEY}")

    try:
        # Perform server-to-server validation
        response = requests.post(VERIFY_URL, data=verify_data)
        result = response.json()
        print(f"DEBUG: hCaptcha full response: {result}")

        if result.get('success'):
            return jsonify({
                "success": True, 
                "message": "Login successful and hCaptcha verified",
                "hcaptcha_result": result
            }), 200
        else:
            print(f"DEBUG: Verification failed with errors: {result.get('error-codes')}")
            return jsonify({
                "success": False, 
                "message": "hCaptcha verification failed",
                "errors": result.get('error-codes', [])
            }), 400

    except Exception as e:
        return jsonify({"success": False, "message": f"Server error: {str(e)}"}), 500
if __name__ == '__main__':
    port = int(os.getenv("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
