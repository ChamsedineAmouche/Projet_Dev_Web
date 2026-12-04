from flask import Flask, request
from flask_cors import CORS
from werkzeug.security import check_password_hash

import jwt_utils

ADMIN_PASSWORD_HASH = 'scrypt:32768:8:1$Gl81NS6tyu1GwEZ6$a21f871675185fb8664f3b7f559882c39b9acd34aaed4711f24089bbb6b0afe13ae075b7ba89f57d93fa8e03ce919674d56277cc21f237e9423ab0b9b0f33cd6'

app = Flask(__name__)
CORS(app)

@app.route('/')
def hello_world():
	x = 'world'
	return f"Hello, {x}"

@app.route('/quiz-info', methods=['GET'])
def GetQuizInfo():
	return {"size": 0, "scores": []}, 200

@app.route('/login', methods=['POST'])
def login():
    payload = request.get_json(silent=True)
    password = payload.get('password') if isinstance(payload, dict) else None
    if isinstance(password, str) and check_password_hash(ADMIN_PASSWORD_HASH, password):
        return {'token': jwt_utils.build_token()}
    return 'Unauthorized', 401

if __name__ == "__main__":
    app.run()