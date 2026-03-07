from dataclasses import dataclass
from typing import Dict, Any

@dataclass
class Member:
    member_id: str
    name: str
    age: int
    membership_type: str
    monthly_fee: float
    join_date: str
    active: bool = True


@dataclass
class FitnessClass:
    class_id: str
    name: str
    capacity: int
    enrolled_count: int
    difficulty: str


@dataclass
class GymRule:
    rule_id: int
    rule_schema: Dict[str, Any]
    rule_output: Dict[str, Any]
    rule_priority: int
    active: bool
    version: int