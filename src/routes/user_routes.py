from flasgger import swag_from
from flask import Blueprint, jsonify, request

from src.controllers import create_user_controller, get_users_controller, update_user_controller
from src.swagger_specs import USER_CREATE_SPEC, USER_LIST_SPEC, USER_UPDATE_SPEC


user_bp = Blueprint("users", __name__)


@user_bp.route("/users", methods=["POST"])
@swag_from(USER_CREATE_SPEC)
def create_user_route():
    payload, status = create_user_controller(request.get_json(silent=True))
    return jsonify(payload), status


@user_bp.route("/users", methods=["GET"])
@swag_from(USER_LIST_SPEC)
def get_users_route():
    payload, status = get_users_controller()
    return jsonify(payload), status


@user_bp.route("/users/<int:user_id>", methods=["PUT"])
@swag_from(USER_UPDATE_SPEC)
def update_user_route(user_id):
    payload, status = update_user_controller(user_id, request.get_json(silent=True))
    return jsonify(payload), status
