from src.models import User


def check_role(user_id, allowed_roles):
    if not user_id:
        return False

    user = User.query.get(user_id)
    return bool(user and user.role in allowed_roles)
