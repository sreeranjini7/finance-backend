from src.db import db


class Record(db.Model):
    __tablename__ = "records"

    id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Float, nullable=False)
    type = db.Column(db.String(20), nullable=False)
    category = db.Column(db.String(50))
    date = db.Column(db.Date)
    notes = db.Column(db.String(255))
    user_id = db.Column(db.Integer, nullable=False)
    is_deleted = db.Column(db.Boolean, default=False)

    def to_dict(self):
        return {
            "id": self.id,
            "amount": self.amount,
            "type": self.type,
            "category": self.category,
            "date": str(self.date) if self.date else None,
            "notes": self.notes,
            "user_id": self.user_id,
            "is_deleted": self.is_deleted,
        }
