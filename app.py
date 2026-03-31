from flask import Flask, jsonify, request

app = Flask(__name__)

# Basic GET endpoint
@app.route('/', methods=['GET'])
def hello():
    return jsonify({'message': 'Hello, World!'})

# GET endpoint with URL parameter
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    return jsonify({'user_id': user_id, 'name': f'User {user_id}'})

# POST endpoint that accepts JSON data
@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    return jsonify({'message': 'User created', 'data': data}), 201

# PUT endpoint to update data
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    return jsonify({'message': f'User {user_id} updated', 'data': data})

# DELETE endpoint
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    return jsonify({'message': f'User {user_id} deleted'}), 204

if __name__ == '__main__':
    app.run(debug=True, port=5000)
