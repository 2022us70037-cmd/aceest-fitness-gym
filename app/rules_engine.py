import json
from typing import Dict, Any, List, Optional

class RulesEngine:
    """
    Rules engine inspired by the unsecuredRankRule SQL structure
    Evaluates member eligibility for different fitness programs
    """

    def __init__(self):
        self.rules = self._load_rules()

    def _load_rules(self) -> List[Dict]:
        """Load rules similar to SQL structure"""
        return [
            {
                "ruleId": 1001,
                "ruleSchema": {
                    "all": [
                        {"fact": "age", "value": 18, "operator": "greaterThanInclusive"},
                        {"fact": "age", "value": 60, "operator": "lessThanInclusive"},
                        {"fact": "membershipType", "value": ["premium", "vip"], "operator": "in"}
                    ]
                },
                "ruleOutput": {
                    "rank": 1,
                    "program": "Advanced Fitness",
                    "discount": 20,
                    "leadBucket": "HIGH_VALUE"
                },
                "rulePriority": 1,
                "active": True
            },
            {
                "ruleId": 1002,
                "ruleSchema": {
                    "all": [
                        {"fact": "age", "value": 18, "operator": "greaterThanInclusive"},
                        {"fact": "age", "value": 45, "operator": "lessThanInclusive"},
                        {"fact": "attendance_rate", "value": 80, "operator": "greaterThanInclusive"},
                        {"fact": "membershipType", "value": ["basic", "premium"], "operator": "in"}
                    ]
                },
                "ruleOutput": {
                    "rank": 2,
                    "program": "Elite Training",
                    "discount": 15,
                    "leadBucket": "REGULAR"
                },
                "rulePriority": 2,
                "active": True
            },
            {
                "ruleId": 1003,
                "ruleSchema": {
                    "all": [
                        {"fact": "age", "value": 18, "operator": "greaterThanInclusive"},
                        {"fact": "age", "value": 30, "operator": "lessThanInclusive"},
                        {"fact": "membershipType", "value": ["basic"], "operator": "in"},
                        {"fact": "referral_count", "value": 3, "operator": "greaterThanInclusive"}
                    ]
                },
                "ruleOutput": {
                    "rank": 3,
                    "program": "Youth Program",
                    "discount": 10,
                    "leadBucket": "YOUNG_REFERRER"
                },
                "rulePriority": 3,
                "active": True
            },
            {
                "ruleId": 1004,
                "ruleSchema": {
                    "all": [
                        {"fact": "membership_duration_months", "value": 12, "operator": "greaterThanInclusive"},
                        {"fact": "attendance_rate", "value": 70, "operator": "greaterThanInclusive"},
                        {"fact": "membershipType", "value": ["basic", "premium", "vip"], "operator": "in"}
                    ]
                },
                "ruleOutput": {
                    "rank": 4,
                    "program": "Loyalty Rewards",
                    "discount": 25,
                    "leadBucket": "LOYAL"
                },
                "rulePriority": 4,
                "active": True
            }
        ]

    def evaluate_rule(self, rule: Dict, facts: Dict) -> bool:
        """Evaluate a single rule against facts"""
        if "all" in rule["ruleSchema"]:
            conditions = rule["ruleSchema"]["all"]

            for condition in conditions:
                fact_name = condition["fact"]
                fact_value = facts.get(fact_name)
                expected_value = condition["value"]
                operator = condition["operator"]

                if not self._evaluate_condition(fact_value, expected_value, operator):
                    return False

            return True

        return False

    def _evaluate_condition(self, fact_value: Any, expected_value: Any, operator: str) -> bool:
        """Evaluate a single condition"""
        try:
            if operator == "greaterThanInclusive":
                return fact_value >= expected_value
            elif operator == "lessThanInclusive":
                return fact_value <= expected_value
            elif operator == "equal":
                return fact_value == expected_value
            elif operator == "in":
                return fact_value in expected_value
            elif operator == "notIn":
                return fact_value not in expected_value
            else:
                return False
        except (TypeError, ValueError):
            return False

    def process_member(self, member_data: Dict) -> Dict:
        """Process member through rules engine"""
        results = []

        for rule in self.rules:
            if rule["active"] and self.evaluate_rule(rule, member_data):
                results.append({
                    "rule_id": rule["ruleId"],
                    "output": rule["ruleOutput"],
                    "priority": rule["rulePriority"]
                })

        best_program = None
        if results:
            # First, check if any HIGH_VALUE program exists (rule 1001 with leadBucket = "HIGH_VALUE")
            high_value_program = next(
                (r for r in results if r["output"].get("leadBucket") == "HIGH_VALUE"), 
                None
            )
            
            if high_value_program:
                # If HIGH_VALUE program exists, select it regardless of discount
                best_program = high_value_program["output"]
            else:
                # Otherwise, select the program with the highest discount
                best_program = max(results, key=lambda x: x["output"]["discount"])["output"]
        
        return {
            "member_id": member_data.get("member_id"),
            "eligible_programs": results,
            "best_program": best_program
        }