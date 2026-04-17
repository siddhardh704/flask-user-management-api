from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory storage
users = []

# -------------------- GET --------------------
# Get all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200


# -------------------- POST --------------------
# Add a new user
@app.route('/users', methods=['POST'])
def add_user():
    data = request.json
    
    user = {
        "id": data.get("id"),
        "name": data.get("name")
    }
    
    users.append(user)
    return jsonify({"message": "User added successfully"}), 201


# -------------------- PUT --------------------
# Update user by id
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.json
    
    for user in users:
        if user["id"] == user_id:
            user["name"] = data.get("name", user["name"])
            return jsonify({"message": "User updated successfully"}), 200
    
    return jsonify({"message": "User not found"}), 404


# -------------------- DELETE --------------------
# Delete user by id
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    for user in users:
        if user["id"] == user_id:
            users.remove(user)
            return jsonify({"message": "User deleted successfully"}), 200
    
    return jsonify({"message": "User not found"}), 404


# -------------------- RUN APP --------------------
if __name__ == '__main__':
    app.run(debug=True)