from src.db import db
from src.models import Record


def create_record(amount, record_type, category, record_date, notes, user_id):
    record = Record(
        amount=amount,
        type=record_type,
        category=category,
        date=record_date,
        notes=notes,
        user_id=user_id,
    )
    db.session.add(record)
    db.session.commit()
    return record


def build_records_query(record_type=None, category=None, record_date=None):
    query = Record.query.filter_by(is_deleted=False)

    if record_type:
        query = query.filter_by(type=record_type)
    if category:
        query = query.filter_by(category=category)
    if record_date:
        query = query.filter_by(date=record_date)

    return query


def get_record_by_id(record_id):
    return Record.query.filter_by(id=record_id, is_deleted=False).first()


def update_record(record, amount=None, record_type=None, category=None, record_date=None, notes=None):
    if amount is not None:
        record.amount = amount
    if record_type is not None:
        record.type = record_type
    if category is not None:
        record.category = category
    if record_date is not None:
        record.date = record_date
    if notes is not None:
        record.notes = notes

    db.session.commit()
    return record


def soft_delete_record(record):
    record.is_deleted = True
    db.session.commit()
    return record


def get_active_records():
    return Record.query.filter_by(is_deleted=False).all()


def get_recent_records(limit=5):
    return Record.query.filter_by(is_deleted=False).order_by(Record.id.desc()).limit(limit).all()
