USER_CREATE_SPEC = {
    "tags": ["Users"],
    "summary": "Create a user",
    "requestBody": {
        "required": True,
        "content": {
            "application/json": {
                "schema": {
                    "type": "object",
                    "required": ["user_id", "name", "role"],
                    "properties": {
                        "user_id": {"type": "integer"},
                        "name": {"type": "string"},
                        "role": {"type": "string", "enum": ["admin", "analyst", "viewer"]},
                    },
                }
            }
        },
    },
    "responses": {"201": {"description": "User created"}, "403": {"description": "Forbidden"}},
}

USER_LIST_SPEC = {
    "tags": ["Users"],
    "summary": "Get all users",
    "responses": {"200": {"description": "List of users"}},
}

USER_UPDATE_SPEC = {
    "tags": ["Users"],
    "summary": "Update user role or status",
    "parameters": [{"name": "user_id", "in": "path", "required": True, "schema": {"type": "integer"}}],
    "requestBody": {
        "required": True,
        "content": {
            "application/json": {
                "schema": {
                    "type": "object",
                    "required": ["user_id"],
                    "properties": {
                        "user_id": {"type": "integer"},
                        "role": {"type": "string", "enum": ["admin", "analyst", "viewer"]},
                        "status": {"type": "string", "enum": ["active", "inactive"]},
                    },
                }
            }
        },
    },
    "responses": {"200": {"description": "User updated"}, "404": {"description": "User not found"}},
}

RECORD_CREATE_SPEC = {
    "tags": ["Records"],
    "summary": "Create a financial record",
    "requestBody": {
        "required": True,
        "content": {
            "application/json": {
                "schema": {
                    "type": "object",
                    "required": ["user_id", "amount", "type"],
                    "properties": {
                        "user_id": {"type": "integer"},
                        "amount": {"type": "number"},
                        "type": {"type": "string", "enum": ["income", "expense"]},
                        "category": {"type": "string"},
                        "date": {"type": "string", "example": "2026-04-03"},
                        "notes": {"type": "string"},
                    },
                }
            }
        },
    },
    "responses": {"201": {"description": "Record created"}},
}

RECORD_LIST_SPEC = {
    "tags": ["Records"],
    "summary": "Get records with filters and pagination",
    "parameters": [
        {"name": "user_id", "in": "query", "required": False, "schema": {"type": "integer"}},
        {"name": "type", "in": "query", "required": False, "schema": {"type": "string"}},
        {"name": "category", "in": "query", "required": False, "schema": {"type": "string"}},
        {"name": "date", "in": "query", "required": False, "schema": {"type": "string"}},
        {"name": "page", "in": "query", "required": False, "schema": {"type": "integer", "default": 1}},
        {"name": "per_page", "in": "query", "required": False, "schema": {"type": "integer", "default": 10}},
    ],
    "requestBody": {
        "required": False,
        "content": {
            "application/json": {
                "schema": {
                    "type": "object",
                    "properties": {"user_id": {"type": "integer"}},
                }
            }
        },
    },
    "responses": {"200": {"description": "Paginated records"}},
}

RECORD_UPDATE_SPEC = {
    "tags": ["Records"],
    "summary": "Update a financial record",
    "parameters": [{"name": "record_id", "in": "path", "required": True, "schema": {"type": "integer"}}],
    "requestBody": {
        "required": True,
        "content": {
            "application/json": {
                "schema": {
                    "type": "object",
                    "required": ["user_id"],
                    "properties": {
                        "user_id": {"type": "integer"},
                        "amount": {"type": "number"},
                        "type": {"type": "string", "enum": ["income", "expense"]},
                        "category": {"type": "string"},
                        "date": {"type": "string", "example": "2026-04-03"},
                        "notes": {"type": "string"},
                    },
                }
            }
        },
    },
    "responses": {"200": {"description": "Record updated"}, "404": {"description": "Record not found"}},
}

RECORD_DELETE_SPEC = {
    "tags": ["Records"],
    "summary": "Soft delete a record",
    "parameters": [{"name": "record_id", "in": "path", "required": True, "schema": {"type": "integer"}}],
    "requestBody": {
        "required": True,
        "content": {
            "application/json": {
                "schema": {
                    "type": "object",
                    "required": ["user_id"],
                    "properties": {"user_id": {"type": "integer"}},
                }
            }
        },
    },
    "responses": {"200": {"description": "Record deleted"}},
}

SUMMARY_SPEC = {
    "tags": ["Dashboard"],
    "summary": "Get income, expense and balance summary",
    "responses": {"200": {"description": "Summary payload"}},
}

RECENT_SPEC = {
    "tags": ["Dashboard"],
    "summary": "Get latest 5 records",
    "responses": {"200": {"description": "Recent activity"}},
}

TRENDS_SPEC = {
    "tags": ["Dashboard"],
    "summary": "Get monthly trends",
    "responses": {"200": {"description": "Monthly trends"}},
}
