from flask import Blueprint, request, jsonify
from Utils.db import SessionLocal
from Models.tracking_log import TrackingLog, ItemType, ActionType

sync_bp = Blueprint("sync", __name__)

@sync_bp.route("/sync", methods=["POST"])
def sync_logs():
    data = request.json
    if data is None:
        return jsonify({"error": "Invalid or missing JSON body"}), 400
    checkpoint_id = data.get("checkpoint_id")
    logs = data.get("logs", [])

    if not checkpoint_id or not logs:
        return jsonify({"error": "Missing checkpoint_id or logs"}), 400

    session = SessionLocal()
    try:
        for log in logs:
            new_log = TrackingLog(
                log_id=log["log_id"],
                checkpoint_id=checkpoint_id,
                item_type=ItemType(log["item_type"]),
                item_id=log["item_id"],
                action=ActionType(log["action"]),
                quantity=log["quantity"],
                timestamp=log["timestamp"],
                sync_status="synced"
            )
            session.add(new_log)

        session.commit()
        return jsonify({"status": "ok", "count": len(logs)}), 200

    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        session.close()

