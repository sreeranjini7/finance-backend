from datetime import datetime

from src.auth import check_role
from src.crud import (
    build_records_query,
    create_record,
    get_record_by_id,
    soft_delete_record,
    update_record,
)


ALLOWED_RECORD_TYPES = {"income", "expense"}


def _parse_date(date_value):
    if not date_value:
        return None
    if isinstance(date_value, str):
        try:
            return datetime.strptime(date_value, "%Y-%m-%d").date()
        except ValueError:
            return "invalid"
    return date_value


def _extract_user_id(data, args):
    payload = data or {}
    return payload.get("user_id") or args.get("user_id", type=int)


def create_record_controller(data):
    if not data:
        return {"error": "Request body is required"}, 400

    requesting_user_id = data.get("user_id")
    if not check_role(requesting_user_id, ["admin"]):
        return {"error": "Only admin can add records"}, 403

    amount = data.get("amount")
    record_type = data.get("type")
    if amount is None or not record_type:
        return {"error": "amount and type are required"}, 400

    if record_type not in ALLOWED_RECORD_TYPES:
        return {"error": "type must be either income or expense"}, 400

    record_date = _parse_date(data.get("date"))
    if record_date == "invalid":
        return {"error": "date must be in YYYY-MM-DD format"}, 400

    record = create_record(
        amount=amount,
        record_type=record_type,
        category=data.get("category"),
        record_date=record_date,
        notes=data.get("notes"),
        user_id=requesting_user_id,
    )
    return {"id": record.id, "amount": record.amount, "type": record.type}, 201


def get_records_controller(data, args):
    requesting_user_id = _extract_user_id(data, args)
    if not check_role(requesting_user_id, ["admin", "analyst"]):
        return {"error": "Access denied"}, 403

    record_type = args.get("type")
    category = args.get("category")
    raw_date = args.get("date")
    page = args.get("page", 1, type=int)
    per_page = args.get("per_page", 10, type=int)

    query_date = _parse_date(raw_date)
    if query_date == "invalid":
        return {"error": "date must be in YYYY-MM-DD format"}, 400

    query = build_records_query(record_type=record_type, category=category, record_date=query_date)
    paginated = query.paginate(page=page, per_page=per_page, error_out=False)

    return {
        "page": page,
        "per_page": per_page,
        "total": paginated.total,
        "pages": paginated.pages,
        "records": [
            {
                "id": record.id,
                "amount": record.amount,
                "type": record.type,
                "category": record.category,
                "date": str(record.date) if record.date else None,
                "notes": record.notes,
            }
            for record in paginated.items
        ],
    }, 200


def update_record_controller(record_id, data):
    if not data:
        return {"error": "Request body is required"}, 400

    requesting_user_id = data.get("user_id")
    if not check_role(requesting_user_id, ["admin"]):
        return {"error": "Only admin can update records"}, 403

    record = get_record_by_id(record_id)
    if not record:
        return {"error": "Record not found"}, 404

    record_type = data.get("type")
    if record_type is not None and record_type not in ALLOWED_RECORD_TYPES:
        return {"error": "type must be either income or expense"}, 400

    record_date = _parse_date(data.get("date"))
    if record_date == "invalid":
        return {"error": "date must be in YYYY-MM-DD format"}, 400

    updated = update_record(
        record,
        amount=data.get("amount"),
        record_type=record_type,
        category=data.get("category"),
        record_date=record_date,
        notes=data.get("notes"),
    )
    return {"id": updated.id, "amount": updated.amount, "type": updated.type}, 200


def delete_record_controller(record_id, data):
    if not data:
        return {"error": "Request body is required"}, 400

    requesting_user_id = data.get("user_id")
    if not check_role(requesting_user_id, ["admin"]):
        return {"error": "Only admin can delete records"}, 403

    record = get_record_by_id(record_id)
    if not record:
        return {"error": "Record not found"}, 404

    soft_delete_record(record)
    return {"message": "Record deleted successfully"}, 200
