from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+mysqlconnector://root:admin123@127.0.0.1/finance_db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# ---------- MODELS (Database Tables) ----------

class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="viewer")
    status = db.Column(db.String(20), default="active")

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

with app.app_context():
    db.create_all()

# ---------- ACCESS CONTROL ----------

def check_role(user_id, allowed_roles):
    user = User.query.get(user_id)
    if user and user.role in allowed_roles:
        return True
    return False

# ---------- HOME ----------

@app.route("/")
def home():
    return "Finance Backend is running!"

# ---------- USER ROUTES ----------

@app.route("/users", methods=["POST"])
def create_user():
    data = request.json
    if not data:
        return jsonify({"error": "Request body is required"}), 400
    user_id = data.get("user_id")
    if not check_role(user_id, ["admin"]):
        return jsonify({"error": "Only admin can create users"}), 403
    if not data.get("name") or not data.get("role"):
        return jsonify({"error": "name and role are required"}), 400
    user = User(name=data["name"], role=data["role"])
    db.session.add(user)
    db.session.commit()
    return jsonify({"id": user.id, "name": user.name, "role": user.role}), 201

@app.route("/users", methods=["GET"])
def get_users():
    users = User.query.all()
    return jsonify([{"id": u.id, "name": u.name, "role": u.role, "status": u.status} for u in users])

@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    data = request.json
    if not data:
        return jsonify({"error": "Request body is required"}), 400
    requesting_user_id = data.get("user_id")
    if not check_role(requesting_user_id, ["admin"]):
        return jsonify({"error": "Only admin can update users"}), 403
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    user.role = data.get("role", user.role)
    user.status = data.get("status", user.status)
    db.session.commit()
    return jsonify({"id": user.id, "name": user.name, "role": user.role, "status": user.status})

# ---------- RECORD ROUTES ----------

@app.route("/records", methods=["POST"])
def add_record():
    data = request.json
    if not data:
        return jsonify({"error": "Request body is required"}), 400
    user_id = data.get("user_id")
    if not check_role(user_id, ["admin"]):
        return jsonify({"error": "Only admin can add records"}), 403
    if not data.get("amount") or not data.get("type"):
        return jsonify({"error": "amount and type are required"}), 400
    record = Record(
        amount=data["amount"],
        type=data["type"],
        category=data.get("category"),
        date=data.get("date"),
        notes=data.get("notes"),
        user_id=user_id
    )
    db.session.add(record)
    db.session.commit()
    return jsonify({"id": record.id, "amount": record.amount, "type": record.type}), 201

@app.route("/records", methods=["GET"])
def get_records():
    data = request.json or {}
    user_id = data.get("user_id")
    if not check_role(user_id, ["admin", "analyst"]):
        return jsonify({"error": "Access denied"}), 403
    record_type = request.args.get("type")
    category = request.args.get("category")
    date = request.args.get("date")
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 10, type=int)
    query = Record.query.filter_by(is_deleted=False)
    if record_type:
        query = query.filter_by(type=record_type)
    if category:
        query = query.filter_by(category=category)
    if date:
        query = query.filter_by(date=date)
    paginated = query.paginate(page=page, per_page=per_page, error_out=False)
    return jsonify({
        "page": page,
        "per_page": per_page,
        "total": paginated.total,
        "pages": paginated.pages,
        "records": [{
            "id": r.id,
            "amount": r.amount,
            "type": r.type,
            "category": r.category,
            "date": str(r.date),
            "notes": r.notes
        } for r in paginated.items]
    })

@app.route("/records/<int:record_id>", methods=["PUT"])
def update_record(record_id):
    data = request.json
    if not data:
        return jsonify({"error": "Request body is required"}), 400
    user_id = data.get("user_id")
    if not check_role(user_id, ["admin"]):
        return jsonify({"error": "Only admin can update records"}), 403
    record = Record.query.filter_by(id=record_id, is_deleted=False).first()
    if not record:
        return jsonify({"error": "Record not found"}), 404
    record.amount = data.get("amount", record.amount)
    record.type = data.get("type", record.type)
    record.category = data.get("category", record.category)
    record.date = data.get("date", record.date)
    record.notes = data.get("notes", record.notes)
    db.session.commit()
    return jsonify({"id": record.id, "amount": record.amount, "type": record.type})

@app.route("/records/<int:record_id>", methods=["DELETE"])
def delete_record(record_id):
    data = request.json
    if not data:
        return jsonify({"error": "Request body is required"}), 400
    user_id = data.get("user_id")
    if not check_role(user_id, ["admin"]):
        return jsonify({"error": "Only admin can delete records"}), 403
    record = Record.query.filter_by(id=record_id, is_deleted=False).first()
    if not record:
        return jsonify({"error": "Record not found"}), 404
    record.is_deleted = True
    db.session.commit()
    return jsonify({"message": "Record deleted successfully"})

# ---------- SUMMARY ----------

@app.route("/summary", methods=["GET"])
def get_summary():
    records = Record.query.filter_by(is_deleted=False).all()
    total_income = sum(r.amount for r in records if r.type == "income")
    total_expense = sum(r.amount for r in records if r.type == "expense")
    category_totals = {}
    for r in records:
        if r.category:
            if r.category not in category_totals:
                category_totals[r.category] = 0
            category_totals[r.category] += r.amount
    return jsonify({
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": total_income - total_expense,
        "category_wise": category_totals
    })

@app.route("/recent", methods=["GET"])
def recent_activity():
    records = Record.query.filter_by(is_deleted=False).order_by(Record.id.desc()).limit(5).all()
    return jsonify([{
        "id": r.id,
        "amount": r.amount,
        "type": r.type,
        "category": r.category,
        "date": str(r.date),
        "notes": r.notes
    } for r in records])

@app.route("/trends", methods=["GET"])
def monthly_trends():
    records = Record.query.filter_by(is_deleted=False).all()
    trends = {}
    for r in records:
        if r.date:
            month = str(r.date)[:7]
            if month not in trends:
                trends[month] = {"income": 0, "expense": 0}
            if r.type == "income":
                trends[month]["income"] += r.amount
            elif r.type == "expense":
                trends[month]["expense"] += r.amount
    return jsonify(trends)

# ---------- RUN ----------

if __name__ == "__main__":
    app.run(debug=True)