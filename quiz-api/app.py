from flask import Flask, request
from flask_cors import CORS
from werkzeug.security import check_password_hash
from question import question_from_json, question_to_json
from question_db import (insert_question, get_question_by_id, get_question_by_position, delete_question, delete_all_questions, update_question)
from participation_db import add_participation, delete_all_participations, get_quiz_summary
from db_setup import rebuild_database
import jwt_utils

ADMIN_PASSWORD_HASH = 'scrypt:32768:8:1$hCO4EPDkk6MrpNa9$133a48542e23ac4d65f65160ba09d93e0e4bc856f41564900b91d31a089a3079766bf60506f788daba7b5530b3ad18daa00d9a635a825e993b1530f4b7f69590'

app = Flask(__name__)
CORS(app)

@app.route('/')
def hello_world():
	x = 'world'
	return f"Hello, {x}"

@app.route('/quiz-info', methods=['GET'])
def quiz_info():
    return get_quiz_summary(), 200


@app.route('/participations', methods=['POST'])
def post_participation():
    try:
        result = add_participation(request.get_json(silent=True))
    except ValueError as error:
        return {'error': str(error)}, 400
    return result, 200


@app.route('/participations/all', methods=['DELETE'])
def remove_all_participations():
    if not is_admin():
        return 'Unauthorized', 401
    delete_all_participations()
    return '', 204

@app.route('/login', methods=['POST'])
def login():
    payload = request.get_json(silent=True)
    password = payload.get('password') if isinstance(payload, dict) else None
    if isinstance(password, str) and check_password_hash(ADMIN_PASSWORD_HASH, password):
        return {'token': jwt_utils.build_token()}
    return 'Unauthorized', 401

def is_admin():
    scheme, _, token = request.headers.get('Authorization', '').partition(' ')
    if scheme != 'Bearer' or not token:
        return False
    try:
        return jwt_utils.decode_token(token) == 'quiz-app-admin'
    except jwt_utils.JwtError:
        return False
    
@app.route('/questions', methods=['POST'])
def post_question():
    if not is_admin():
        return 'Unauthorized', 401
    try:
        question = question_from_json(request.get_json(silent=True))
        question_id = insert_question(question)
    except ValueError as error:
        return {'error': str(error)}, 400
    return {'id': question_id}, 200

@app.route('/questions/<int:question_id>', methods=['GET'])
def get_question(question_id):
    question = get_question_by_id(question_id)
    if question is None:
        return {'error': 'Question introuvable'}, 404
    return question_to_json(question), 200


@app.route('/questions', methods=['GET'])
def get_question_at_position():
    position = request.args.get('position', type=int)
    if position is None:
        return {'error': 'Le paramètre position est obligatoire'}, 400
    question = get_question_by_position(position)
    if question is None:
        return {'error': 'Question introuvable'}, 404
    return question_to_json(question), 200

@app.route('/questions/all', methods=['DELETE'])
def remove_all_questions():
    if not is_admin():
        return 'Unauthorized', 401
    delete_all_questions()
    return '', 204


@app.route('/questions/<int:question_id>', methods=['DELETE'])
def remove_question(question_id):
    if not is_admin():
        return 'Unauthorized', 401
    if not delete_question(question_id):
        return {'error': 'Question introuvable'}, 404
    return '', 204

@app.route('/questions/<int:question_id>', methods=['PUT'])
def put_question(question_id):
    if not is_admin():
        return 'Unauthorized', 401
    try:
        question = question_from_json(request.get_json(silent=True))
        found = update_question(question_id, question)
    except ValueError as error:
        return {'error': str(error)}, 400
    if not found:
        return {'error': 'Question introuvable'}, 404
    return '', 204

@app.route('/rebuild-db', methods=['POST'])
def rebuild_db():
    if not is_admin():
        return 'Unauthorized', 401
    rebuild_database()
    return 'Ok', 200

if __name__ == "__main__":
    app.run()