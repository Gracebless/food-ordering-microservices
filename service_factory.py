
import sqlite3
import json
from flask import Flask, request, jsonify

def create_service(name, db_name, required_fields, seed_data=None):
    app = Flask(name)

    def get_db():
        conn = sqlite3.connect(db_name)
        conn.row_factory = sqlite3.Row
        conn.execute("""
            CREATE TABLE IF NOT EXISTS records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data TEXT NOT NULL
            )
        """)
        if seed_data:
            count = conn.execute(
                "SELECT COUNT(*) FROM records"
            ).fetchone()[0]
            if count == 0:
                for item in seed_data:
                    conn.execute(
                        "INSERT INTO records (data) VALUES (?)",
                        (json.dumps(item),)
                    )
                conn.commit()
        return conn

    @app.route("/", methods=["GET"])
    def home():
        return jsonify({
            "service": name,
            "status": "running"
        })

    @app.route("/health", methods=["GET"])
    def health():
        return jsonify({"status": "healthy", "service": name})

    @app.route("/records", methods=["GET", "POST"])
    def records():
        conn = get_db()

        if request.method == "GET":
            rows = conn.execute("SELECT * FROM records").fetchall()
            result = [
                {"id": row["id"], **json.loads(row["data"])}
                for row in rows
            ]
            conn.close()
            return jsonify(result)

        data = request.get_json(silent=True) or {}
        missing = [f for f in required_fields if f not in data]

        if missing:
            conn.close()
            return jsonify({"error": "Missing fields", "fields": missing}), 400

        cur = conn.execute(
            "INSERT INTO records (data) VALUES (?)",
            (json.dumps(data),)
        )
        conn.commit()
        record_id = cur.lastrowid
        conn.close()

        return jsonify({
            "id": record_id,
            "message": name + " created"
        }), 201

    @app.route("/records/<int:record_id>",
               methods=["GET", "PUT", "PATCH", "DELETE"])
    def record(record_id):
        conn = get_db()
        row = conn.execute(
            "SELECT * FROM records WHERE id = ?", (record_id,)
        ).fetchone()

        if row is None:
            conn.close()
            return jsonify({"error": "Record not found"}), 404

        data = json.loads(row["data"])

        if request.method == "GET":
            conn.close()
            return jsonify({"id": record_id, **data})

        if request.method == "DELETE":
            conn.execute(
                "DELETE FROM records WHERE id = ?", (record_id,)
            )
            conn.commit()
            conn.close()
            return jsonify({"message": "Record deleted"})

        updated = request.get_json(silent=True) or {}
        data.update(updated)

        missing = [f for f in required_fields if f not in data]
        if missing:
            conn.close()
            return jsonify({"error": "Missing fields", "fields": missing}), 400

        conn.execute(
            "UPDATE records SET data = ? WHERE id = ?",
            (json.dumps(data), record_id)
        )
        conn.commit()
        conn.close()

        return jsonify({"id": record_id, **data})

    return app
