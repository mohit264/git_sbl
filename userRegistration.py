// user Regisistration API
// Resolving merge properly
import json
from flask import Flask, request, jsonify
app = Flask(__name__)
@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    # Here you would add code to save the user to a database
    return jsonify({'message': 'User registered successfully'}), 201

