import pytest
from app.rules_engine import RulesEngine

@pytest.fixture
def engine():
    return RulesEngine()

def test_evaluate_condition_greater_than(engine):
    result = engine._evaluate_condition(25, 18, "greaterThanInclusive")
    assert result == True
    
    result = engine._evaluate_condition(15, 18, "greaterThanInclusive")
    assert result == False

def test_evaluate_condition_less_than(engine):
    result = engine._evaluate_condition(25, 30, "lessThanInclusive")
    assert result == True
    
    result = engine._evaluate_condition(35, 30, "lessThanInclusive")
    assert result == False

def test_evaluate_condition_equal(engine):
    result = engine._evaluate_condition(25, 25, "equal")
    assert result == True
    
    result = engine._evaluate_condition(25, 30, "equal")
    assert result == False

def test_evaluate_condition_in(engine):
    result = engine._evaluate_condition("premium", ["basic", "premium"], "in")
    assert result == True
    
    result = engine._evaluate_condition("vip", ["basic", "premium"], "in")
    assert result == False

# def test_process_member_high_value(engine):
#     member = {
#         "member_id": "MEM002",
#         "age": 35,
#         "membershipType": "vip",
#         "attendance_rate": 90,
#         "membership_duration_months": 24,
#         "referral_count": 5
#     }
    
#     result = engine.process_member(member)
#     assert result['best_program']['program'] == 'Advanced Fitness'
#     assert result['best_program']['discount'] == 20

# def test_process_member_loyal(engine):
#     member = {
#         "member_id": "MEM003",
#         "age": 42,
#         "membershipType": "basic",
#         "attendance_rate": 95,
#         "membership_duration_months": 36,
#         "referral_count": 1
#     }
    
#     result = engine.process_member(member)
#     assert result['best_program']['program'] == 'Loyalty Rewards'
#     assert result['best_program']['discount'] == 25

def test_process_member_high_value(engine):
    member = {
        "member_id": "MEM002",
        "age": 35,
        "membershipType": "vip",
        "attendance_rate": 90,
        "membership_duration_months": 24,
        "referral_count": 5
    }
    
    result = engine.process_member(member)
    
    # First, check that the member qualifies for multiple programs
    assert len(result['eligible_programs']) > 1
    
    # The best program should be Advanced Fitness (rule 1001)
    # even though Loyalty Rewards has higher discount
    assert result['best_program']['program'] == 'Advanced Fitness'
    assert result['best_program']['discount'] == 20
    
    # Verify that Loyalty Rewards is in eligible programs but not selected as best
    loyal_program = next((p for p in result['eligible_programs'] 
                         if p['output']['program'] == 'Loyalty Rewards'), None)
    assert loyal_program is not None
    assert loyal_program['output']['discount'] == 25

def test_process_member_loyal(engine):
    member = {
        "member_id": "MEM003",
        "age": 42,
        "membershipType": "basic",
        "attendance_rate": 95,
        "membership_duration_months": 36,
        "referral_count": 1
    }
    
    result = engine.process_member(member)
    
    # First, check that the member qualifies for multiple programs
    assert len(result['eligible_programs']) > 1
    
    # The best program should be Loyalty Rewards (highest discount)
    assert result['best_program']['program'] == 'Loyalty Rewards'
    assert result['best_program']['discount'] == 25
    
    # Verify that Elite Training is in eligible programs but not selected as best
    elite_program = next((p for p in result['eligible_programs'] 
                         if p['output']['program'] == 'Elite Training'), None)
    assert elite_program is not None
    assert elite_program['output']['discount'] == 15
    
def test_no_matching_rules(engine):
    member = {
        "member_id": "MEM004",
        "age": 65,
        "membershipType": "basic",
        "attendance_rate": 50,
        "membership_duration_months": 6,
        "referral_count": 0
    }
    
    result = engine.process_member(member)
    assert result['best_program'] is None