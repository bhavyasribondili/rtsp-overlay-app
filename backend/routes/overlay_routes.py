from flask import Blueprint, request, jsonify

overlay_bp = Blueprint('overlay', __name__)

# Placeholder CRUD routes

@overlay_bp.route('/', methods=['GET'])
def get_overlays():
    return jsonify({"message": "Get all overlays - placeholder"})

@overlay_bp.route('/', methods=['POST'])
def create_overlay():
    return jsonify({"message": "Create overlay - placeholder"})

@overlay_bp.route('/<id>', methods=['PUT'])
def update_overlay(id):
    return jsonify({"message": f"Update overlay {id} - placeholder"})

@overlay_bp.route('/<id>', methods=['DELETE'])
def delete_overlay(id):
    return jsonify({"message": f"Delete overlay {id} - placeholder"})
