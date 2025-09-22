from flask import Blueprint, request, jsonify

users_bp = Blueprint("users", __name__)

@users_bp.route("", methods=["POST"])
def create_user():
    data = request.get_json()

    if not data or "name" not in data or "email" not in data:
        return jsonify({"error": "Invalid payload"}), 400

    if "@" not in data["email"]:
        return jsonify({"error": "Invalid email"}), 400

    return jsonify({"message": "User created", "data": data}), 200
