from src.db import db
from src.models import User


def create_user(name, role):
    user = User(name=name, role=role)
    db.session.add(user)
    db.session.commit()
    return user


def get_all_users():
    return User.query.all()


def get_user_by_id(user_id):
    return User.query.get(user_id)


def update_user(user, role=None, status=None):
    if role is not None:
        user.role = role
    if status is not None:
        user.status = status

    db.session.commit()
    return user
