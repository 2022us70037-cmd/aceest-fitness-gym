from flask import Blueprint, request, jsonify
from app.rules_engine import RulesEngine
import json

main = Blueprint('main', __name__)
rules_engine = RulesEngine()

@main.route('/')
def index():
    return jsonify({
        "service": "ACEest Fitness & Gym API",
        "version": "1.0.0",
        "endpoints": {
            "/health": "Health check",
            "/members/process": "Process member through rules engine (POST)",
            "/members/<member_id>/eligibility": "Get member eligibility",
            "/rules": "List all active rules"
        }
    })

@main.route('/health')
def health():
    return jsonify({"status": "healthy", "timestamp": "2026-03-05"})

@main.route('/members/process', methods=['POST'])
def process_member():
    """Process a member through the rules engine"""
    try:
        member_data = request.get_json()
        
        # Validate required fields
        required_fields = ['member_id', 'age', 'membershipType']
        for field in required_fields:
            if field not in member_data:
                return jsonify({"error": f"Missing required field: {field}"}), 400
        
        # Process through rules engine
        result = rules_engine.process_member(member_data)
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@main.route('/members/<member_id>/eligibility', methods=['GET'])
def get_eligibility(member_id):
    """Get eligibility for a specific member"""
    # In a real app, you'd fetch member data from DB
    # This is a mock example
    mock_member = {
        "member_id": member_id,
        "age": 28,
        "membershipType": "premium",
        "attendance_rate": 85,
        "membership_duration_months": 15,
        "referral_count": 2
    }
    
    result = rules_engine.process_member(mock_member)
    return jsonify(result), 200

@main.route('/rules', methods=['GET'])
def list_rules():
    """List all active rules"""
    active_rules = [rule for rule in rules_engine.rules if rule["active"]]
    return jsonify({
        "total_rules": len(active_rules),
        "rules": active_rules
    }), 200