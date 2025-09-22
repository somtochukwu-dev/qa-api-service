from flask import Blueprint, jsonify
import random

orders_bp = Blueprint("orders", __name__)

def get_orders():
    return [
        {"id": 1, "item": "Book"},
        {"id": 2, "item": "Laptop"},
    ]

@orders_bp.route("", methods=["GET"])
def list_orders():
    if random.choice([True, False]):  # simulate flaky service
        return jsonify({"error": "Service unavailable"}), 503
    return jsonify(get_orders()), 200
