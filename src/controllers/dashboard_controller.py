from src.crud import get_active_records, get_recent_records


def get_summary_controller():
    records = get_active_records()

    total_income = sum(record.amount for record in records if record.type == "income")
    total_expense = sum(record.amount for record in records if record.type == "expense")

    category_totals = {}
    for record in records:
        if record.category:
            category_totals.setdefault(record.category, 0)
            category_totals[record.category] += record.amount

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": total_income - total_expense,
        "category_wise": category_totals,
    }, 200


def recent_activity_controller():
    records = get_recent_records(limit=5)
    return [
        {
            "id": record.id,
            "amount": record.amount,
            "type": record.type,
            "category": record.category,
            "date": str(record.date) if record.date else None,
            "notes": record.notes,
        }
        for record in records
    ], 200


def monthly_trends_controller():
    records = get_active_records()
    trends = {}

    for record in records:
        if record.date:
            month = str(record.date)[:7]
            if month not in trends:
                trends[month] = {"income": 0, "expense": 0}
            if record.type == "income":
                trends[month]["income"] += record.amount
            elif record.type == "expense":
                trends[month]["expense"] += record.amount

    return trends, 200
