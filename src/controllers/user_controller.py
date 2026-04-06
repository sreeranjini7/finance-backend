from src.auth import check_role
from src.crud import create_user, get_all_users, get_user_by_id, update_user


def create_user_controller(data):
    if not data:
        return {"error": "Request body is required"}, 400

    requesting_user_id = data.get("user_id")
    if not check_role(requesting_user_id, ["admin"]):
        return {"error": "Only admin can create users"}, 403

    name = data.get("name")
    role = data.get("role")
    if not name or not role:
        return {"error": "name and role are required"}, 400

    user = create_user(name=name, role=role)
    return {"id": user.id, "name": user.name, "role": user.role}, 201


def get_users_controller():
    users = get_all_users()
    return [u.to_dict() for u in users], 200


def update_user_controller(target_user_id, data):
    if not data:
        return {"error": "Request body is required"}, 400

    requesting_user_id = data.get("user_id")
    if not check_role(requesting_user_id, ["admin"]):
        return {"error": "Only admin can update users"}, 403

    user = get_user_by_id(target_user_id)
    if not user:
        return {"error": "User not found"}, 404

    updated = update_user(user, role=data.get("role"), status=data.get("status"))
    return updated.to_dict(), 200
