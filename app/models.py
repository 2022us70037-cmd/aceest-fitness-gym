from dataclasses import dataclass
from typing import Optional, Dict, Any

@dataclass
class Member:
    """Member model for fitness gym"""
    member_id: str
    name: str
    age: int
    membership_type: str  # 'basic', 'premium', 'vip'
    monthly_fee: float
    join_date: str
    active: bool = True
    
@dataclass
class FitnessClass:
    """Fitness class model"""
    class_id: str
    name: str
    capacity: int
    enrolled_count: int
    difficulty: str  # 'beginner', 'intermediate', 'advanced'
    
@dataclass
class GymRule:
    """Rule model similar to SQL structure"""
    rule_id: int
    rule_schema: Dict[str, Any]
    rule_output: Dict[str, Any]
    rule_priority: int
    active: bool
    version: int