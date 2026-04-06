from flasgger import swag_from
from flask import Blueprint, jsonify

from src.controllers import (
    get_summary_controller,
    monthly_trends_controller,
    recent_activity_controller,
)
from src.swagger_specs import RECENT_SPEC, SUMMARY_SPEC, TRENDS_SPEC


dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/summary", methods=["GET"])
@swag_from(SUMMARY_SPEC)
def summary_route():
    payload, status = get_summary_controller()
    return jsonify(payload), status


@dashboard_bp.route("/recent", methods=["GET"])
@swag_from(RECENT_SPEC)
def recent_route():
    payload, status = recent_activity_controller()
    return jsonify(payload), status


@dashboard_bp.route("/trends", methods=["GET"])
@swag_from(TRENDS_SPEC)
def trends_route():
    payload, status = monthly_trends_controller()
    return jsonify(payload), status
