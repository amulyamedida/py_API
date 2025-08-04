from flask import Blueprint, request, jsonify
from services.user_service import (
    get_all_users, get_user_by_id, create_user, update_user,
    delete_user, search_users_by_name, login_user
)

user_bp = Blueprint('user_bp', __name__)

@user_bp.route('/', methods=['GET'])
def route_home():
    return "User Management System is running."

@user_bp.route('/users', methods=['GET'])
def route_get_all_users():
    return jsonify(get_all_users())

@user_bp.route('/user/<user_id>', methods=['GET'])
def route_get_user(user_id):
    user = get_user_by_id(user_id)
    return jsonify(user) if user else ("User not found", 404)

@user_bp.route('/users', methods=['POST'])
def route_create_user():
    create_user(request.get_json())
    return "User created", 201

@user_bp.route('/user/<user_id>', methods=['PUT'])
def route_update_user(user_id):
    update_user(user_id, request.get_json())
    return "User updated"

@user_bp.route('/user/<user_id>', methods=['DELETE'])
def route_delete_user(user_id):
    delete_user(user_id)
    return f"User {user_id} deleted"

@user_bp.route('/search', methods=['GET'])
def route_search_users():
    name = request.args.get('name')
    if not name:
        return "Please provide a name to search", 400
    return jsonify(search_users_by_name(name))

@user_bp.route('/login', methods=['POST'])
def route_login():
    data = request.get_json()
    user = login_user(data['email'], data['password'])
    return jsonify({"status": "success", "user_id": user[0]}) if user else (jsonify({"status": "failed"}), 401)
