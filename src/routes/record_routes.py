from flasgger import swag_from
from flask import Blueprint, jsonify, request

from src.controllers import (
    create_record_controller,
    delete_record_controller,
    get_records_controller,
    update_record_controller,
)
from src.swagger_specs import (
    RECORD_CREATE_SPEC,
    RECORD_DELETE_SPEC,
    RECORD_LIST_SPEC,
    RECORD_UPDATE_SPEC,
)


record_bp = Blueprint("records", __name__)


@record_bp.route("/records", methods=["POST"])
@swag_from(RECORD_CREATE_SPEC)
def add_record_route():
    payload, status = create_record_controller(request.get_json(silent=True))
    return jsonify(payload), status


@record_bp.route("/records", methods=["GET"])
@swag_from(RECORD_LIST_SPEC)
def get_records_route():
    payload, status = get_records_controller(request.get_json(silent=True), request.args)
    return jsonify(payload), status


@record_bp.route("/records/<int:record_id>", methods=["PUT"])
@swag_from(RECORD_UPDATE_SPEC)
def update_record_route(record_id):
    payload, status = update_record_controller(record_id, request.get_json(silent=True))
    return jsonify(payload), status


@record_bp.route("/records/<int:record_id>", methods=["DELETE"])
@swag_from(RECORD_DELETE_SPEC)
def delete_record_route(record_id):
    payload, status = delete_record_controller(record_id, request.get_json(silent=True))
    return jsonify(payload), status
